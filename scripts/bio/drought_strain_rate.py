"""One strain-rate result from the drought and recovery roots, on accepted windows vs all windows (spec
2026-12-07_drought-strain-rate, task c038; docs/proposals/2026-12-07_drought-strain-rate.md).

fit     Per window and track: velocity profile v(s) (measure/info.py velocity_profile, 50 um step) and a least-squares
        fit of richards_velocity (shape 1) with the proposal's bounds and failure rule. One line per track in
        --fits (git-ignored); a rerun skips tracks already fitted. No tracking, no LLM call
stats   Sets A (accepted, kept track), B (all windows with a base track), C (B not A). Root means, bootstrap over
        roots within each condition (10,000 resamples, seed 20261207). Writes windows_fit.csv, roots.csv, stats.csv,
        timecourse.csv, tables.md and the figure CSVs into --out
figure  Runs figure/make_figure.py of --out with --fig-python (Bokeh)
all     fit, stats, figure

  python scripts/bio/drought_strain_rate.py all --cache <c027 track cache> --fig-python <python with bokeh>
"""
import argparse
import csv
import json
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

WINDOWS = ROOT / "results" / "2026-11-18_integrated_run" / "windows.csv"
MANIFEST = ROOT / "manifest" / "root_manifest.csv"
BATCHES = [ROOT / "results" / "2026-10-25_full_batch_1" / "windows.csv",
           ROOT / "results" / "2026-10-25_full_batch_2" / "windows.csv"]
OUT = ROOT / "results" / "2026-12-07_drought_strain_rate"
FITS = ROOT / "staging" / "c038" / "fits.jsonl"
MIDLINE_TAG, TRACK_LENGTH = "ft2", 1000
SEED, N_BOOT = 20261207, 10_000
R2_MIN, MIN_POINTS = 0.9, 5
A_MAX, B_MAX = 5000.0, 0.2                      # um/h, 1/um (zone scale 1/b >= 5 um)
ACCEPTED = {"accepted", "accepted after repair"}
B_EXTRA = {"declined by agent", "step_limit", "paused"}   # with a base track; "declined by rule" is left out
PARAMS = ["c", "peak", "a", "zone"]
UNITS = {"c": "um", "peak": "%/h", "a": "um/h", "zone": "um"}
DROUGHT = ("drought", "mannitol", "control")
COMPARISONS = [  # name, experiment filter, treated, reference
    ("drought", lambda r: r["experiment_type"] == "drought", "mannitol", "control"),
    ("recovery_0727_mtc", lambda r: r["experiment"] == "20260727_recovery_kinematics",
     "mannitol then control", "control then control"),
    ("recovery_0727_mtm", lambda r: r["experiment"] == "20260727_recovery_kinematics",
     "mannitol then mannitol", "control then control"),
    ("recovery_0721_mtc", lambda r: r["experiment"] == "20260721_recovery_kinematics",
     "mannitol then control", "control"),
]


# ---- windows and tracks
def span(wid):
    a, b = wid.split("__w")[1].split("-")
    return float(a), float(b)


def usable(wid, m):
    """True if the window lies inside its root's usable span (manifest), include yes."""
    a, b = span(wid)
    return (m["include"] == "yes" and float(m["usable_from_h"]) - 1e-9 <= a
            and b <= float(m["usable_to_h"]) + 1e-9)


def moved_windows(paths=BATCHES):
    out = set()
    for p in paths:
        out |= {r["window"] for r in csv.DictReader(open(p)) if r.get("moved_copy") == "True"}
    return out


def track_name(wid, settings, moved):
    return f"{wid}_{MIDLINE_TAG}{'_wp_ref' if moved else ''}__{settings}__L{TRACK_LENGTH}.npz"


def window_sets(windows=WINDOWS, manifest=MANIFEST, cache=None, moved=None):
    """Rows (window, root, condition, experiment, from_h, set, track) for sets A, B, C, and counts of left-out
    windows. Windows outside a usable span or of a root not include-yes are dropped before any track is named."""
    man = {r["id"]: r for r in csv.DictReader(open(manifest))}
    moved = moved_windows() if moved is None else moved
    names = set(p.name for p in Path(cache).iterdir()) if cache else None
    rows, left = [], Counter()
    for r in csv.DictReader(open(windows)):
        m = man.get(r["root"])
        if m is None or not usable(r["window"], m):
            left["outside usable span or not include yes"] += 1
            continue
        wid, o = r["window"], r["integrated"]
        mv = wid in moved
        base = track_name(wid, "st1", mv)
        has_base = names is None or base in names
        base_row = dict(window=wid, root=r["root"], condition=m["condition"], experiment=m["experiment"],
                        experiment_type=m["experiment_type"], from_h=span(wid)[0])
        if o in ACCEPTED:
            kept = track_name(wid, r["final_settings"], mv)
            if names is not None and kept not in names:
                left["A: kept track missing"] += 1
            else:
                rows.append(dict(base_row, set="A", track=kept))
        if o in ACCEPTED or o in B_EXTRA:
            if has_base:
                rows.append(dict(base_row, set="B", track=base))
                if o not in ACCEPTED:
                    rows.append(dict(base_row, set="C", track=base))
            else:
                left[f"no base track ({o})"] += 1
        elif o == "declined by rule":
            left["declined by rule (closure not computable)"] += 1
        else:
            left[f"other outcome: {o}"] += 1
    return rows, left


# ---- fit
def model(s, a, b, c):
    """richards_velocity (shape 1): tip-anchored logistic, v(0) = 0, plateau a."""
    from measure.rod import richards_velocity
    v, regr = richards_velocity(a, c, 1.0 / b, shape=1.0)
    return v(s), regr


def fit_profile(s, v):
    """Least-squares fit with the proposal's bounds, start values and failure rule."""
    from scipy.optimize import least_squares
    with np.errstate(over="ignore", divide="ignore", invalid="ignore"):
        return _fit_profile(least_squares, s, v)


def _fit_profile(least_squares, s, v):
    s, v = np.asarray(s, float), np.asarray(v, float)
    ok = np.isfinite(s) & np.isfinite(v)
    s, v = s[ok], v[ok]
    out = dict(n_points=int(len(s)), s_max=float(s.max()) if len(s) else None, a=None, b=None, c=None, zone=None,
               peak=None, g0=None, r2=None, fit_ok=False, fail="")
    if len(s) < MIN_POINTS:
        out["fail"] = "points"
        return out
    smax = float(s.max())
    lo, hi = np.array([0.0, 1.0 / (2 * smax), -smax]), np.array([A_MAX, B_MAX, 2 * smax])
    a0 = float(np.clip(np.median(v[-3:]), 1.0, A_MAX - 1.0))
    above = np.nonzero(v >= a0 / 2)[0]
    if len(above) and above[0] > 0:
        i = above[0]
        c0 = float(np.interp(a0 / 2, [v[i - 1], v[i]], [s[i - 1], s[i]]))
    elif len(above):
        c0 = float(s[0])
    else:
        c0 = smax / 2
    x0 = np.clip([a0, 10.0 / smax, c0], lo, hi)
    try:
        res = least_squares(lambda p: model(s, *p)[0] - v, x0, bounds=(lo, hi), method="trf", max_nfev=2000)
    except (ValueError, FloatingPointError) as e:
        out["fail"] = f"error: {e}"
        return out
    a, b, c = (float(x) for x in res.x)
    g0 = 1.0 / (1.0 + np.exp(b * c))
    ss_res = float(np.sum(res.fun ** 2))
    ss_tot = float(np.sum((v - v.mean()) ** 2))
    r2 = 1.0 - ss_res / ss_tot if ss_tot > 0 else float("nan")
    out.update(a=a, b=b, c=c, zone=1.0 / b, g0=float(g0), r2=r2,
               peak=100.0 * a * b / (4.0 * (1.0 - g0)))               # max of dv/ds, 1/h -> %/h
    fails = []
    if not res.success or res.status <= 0:
        fails.append("no convergence")
    if not 0.0 <= c <= smax:
        fails.append("c outside span")
    if not r2 >= R2_MIN:
        fails.append("r2")
    out["fail"] = "; ".join(fails)
    out["fit_ok"] = not fails
    return out


def fit_track(path):
    from measure import info
    from measure.record import from_tracker_npz
    try:
        p = info.velocity_profile(from_tracker_npz(path))
    except ValueError:                  # no finite strain rate on the track: no profile, a failed fit (< 5 points)
        return fit_profile([], [])
    v = [np.nan if x is None else x for x in p["velocity_um_per_h"]]
    return fit_profile(p["s_um"], v)


def run_fits(rows, cache, fits=FITS, log=print):
    fits = Path(fits)
    fits.parent.mkdir(parents=True, exist_ok=True)
    done = load_fits(fits)
    todo = sorted({r["track"] for r in rows} - set(done))
    log(f"{len(done)} tracks fitted before; {len(todo)} to fit")
    with open(fits, "a") as f:
        for i, t in enumerate(todo, 1):
            f.write(json.dumps(dict(track=t, **fit_track(Path(cache) / t))) + "\n")
            f.flush()
            if i % 100 == 0:
                log(f"fitted {i}")
    return load_fits(fits)


def load_fits(fits=FITS):
    if not Path(fits).exists():
        return {}
    out = {}
    for line in open(fits):
        if line.strip():
            d = json.loads(line)
            out[d["track"]] = d
    return out


# ---- statistics
def boot_mean(x, n=N_BOOT, seed=SEED):
    """Mean of root values and its 95 % percentile CI, roots resampled with replacement."""
    x = np.asarray(x, float)
    rng = np.random.default_rng(seed)
    m = x[rng.integers(0, len(x), (n, len(x)))].mean(axis=1)
    return float(x.mean()), float(np.percentile(m, 2.5)), float(np.percentile(m, 97.5))


def boot_diff(x, y, n=N_BOOT, seed=SEED):
    """mean(x) - mean(y) of root values and its 95 % CI, roots resampled within each group."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    rng = np.random.default_rng(seed)
    d = (x[rng.integers(0, len(x), (n, len(x)))].mean(axis=1)
         - y[rng.integers(0, len(y), (n, len(y)))].mean(axis=1))
    return float(x.mean() - y.mean()), float(np.percentile(d, 2.5)), float(np.percentile(d, 97.5))


def root_means(wrows, key=lambda r: r["root"]):
    """Mean of each parameter over a root's successful fits: {key: {param: value, n_windows: n}}."""
    acc = defaultdict(list)
    for r in wrows:
        if r["fit_ok"]:
            acc[key(r)].append(r)
    return {k: dict({p: float(np.mean([r[p] for r in v])) for p in PARAMS}, n_windows=len(v),
                    root=v[0]["root"], condition=v[0]["condition"], experiment=v[0]["experiment"])
            for k, v in acc.items()}


def compare(wrows, man):
    """Per comparison, set and parameter: estimate and CI of treated minus reference, and per-group counts."""
    out = []
    for name, pick, treat, ref in COMPARISONS:
        for st in "ABC":
            sel = [r for r in wrows if r["set"] == st and pick(man[r["root"]])]
            rm = root_means(sel)
            x = {p: [v[p] for v in rm.values() if v["condition"] == treat] for p in PARAMS}
            y = {p: [v[p] for v in rm.values() if v["condition"] == ref] for p in PARAMS}
            nw = Counter(r["condition"] for r in sel)
            nf = Counter(r["condition"] for r in sel if not r["fit_ok"])
            for p in PARAMS:
                row = dict(comparison=name, set=st, param=p, unit=UNITS[p], treated=treat, reference=ref,
                           n_roots_treated=len(x[p]), n_roots_reference=len(y[p]),
                           n_windows_treated=nw[treat], n_windows_reference=nw[ref],
                           n_failed_treated=nf[treat], n_failed_reference=nf[ref],
                           mean_treated=None, mean_reference=None, diff=None, lo=None, hi=None)
                if x[p]:
                    row["mean_treated"] = float(np.mean(x[p]))
                if y[p]:
                    row["mean_reference"] = float(np.mean(y[p]))
                if x[p] and y[p]:
                    row["diff"], row["lo"], row["hi"] = boot_diff(x[p], y[p])
                out.append(row)
    return out


def timecourse(wrows, man):
    """Per comparison, set, parameter, 2 h bin and condition: mean over roots and its CI; and the difference."""
    out = []
    for name, pick, treat, ref in COMPARISONS:
        for st in "ABC":
            sel = [r for r in wrows if r["set"] == st and pick(man[r["root"]])]
            rm = root_means(sel, key=lambda r: (r["root"], 2 * int(r["from_h"] // 2)))
            for b in sorted({k[1] for k in rm}):
                for p in PARAMS:
                    g = {c: [v[p] for k, v in rm.items() if k[1] == b and v["condition"] == c] for c in (treat, ref)}
                    row = dict(comparison=name, set=st, param=p, unit=UNITS[p], bin_h=b,
                               n_treated=len(g[treat]), n_reference=len(g[ref]))
                    for lab, c in (("treated", treat), ("reference", ref)):
                        row[f"mean_{lab}"], row[f"lo_{lab}"], row[f"hi_{lab}"] = (
                            boot_mean(g[c]) if g[c] else (None, None, None))
                    row["diff"], row["lo"], row["hi"] = (boot_diff(g[treat], g[ref]) if g[treat] and g[ref]
                                                         else (None, None, None))
                    out.append(row)
    return out


def _fmt(x, n=3):
    if x is None or (isinstance(x, float) and not np.isfinite(x)):
        return ""
    return f"{x:.{n}g}" if isinstance(x, float) else str(x)


def write_csv(path, rows, cols=None):
    cols = cols or list(rows[0])
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        for r in rows:
            w.writerow({k: _fmt(r.get(k), 6) if isinstance(r.get(k), float) else r.get(k) for k in cols})


def window_rows(rows, fits):
    out = []
    for r in rows:
        f = fits[r["track"]]
        out.append(dict(r, settings=r["track"].split("__")[2], **{k: f[k] for k in
                   ("a", "b", "c", "zone", "peak", "g0", "r2", "n_points", "s_max", "fit_ok", "fail")}))
    return out


def stats(rows, left, fits, out=OUT, man=None, log=print):
    out = Path(out)
    (out / "figure").mkdir(parents=True, exist_ok=True)
    man = man or {r["id"]: r for r in csv.DictReader(open(MANIFEST))}
    wr = window_rows(rows, fits)
    write_csv(out / "windows_fit.csv", wr, ["root", "condition", "window", "set", "settings", "a", "b", "c", "zone",
                                            "peak", "g0", "r2", "n_points", "s_max", "fit_ok", "fail"])
    roots = []
    for st in "ABC":
        for v in sorted(root_means([r for r in wr if r["set"] == st]).values(), key=lambda v: v["root"]):
            roots.append(dict(v, set=st))
    write_csv(out / "roots.csv", roots, ["root", "condition", "experiment", "set", "n_windows"] + PARAMS)
    cmp_rows = compare(wr, man)
    write_csv(out / "stats.csv", cmp_rows)
    tc = timecourse(wr, man)
    write_csv(out / "timecourse.csv", tc)
    # figure data: panel a (drought c by bin, A and B), panel b (drought differences, A and B)
    write_csv(out / "figure" / "panel_a.csv",
              [r for r in tc if r["comparison"] == "drought" and r["param"] == "c" and r["set"] in "AB"],
              ["set", "bin_h", "n_treated", "mean_treated", "lo_treated", "hi_treated",
               "n_reference", "mean_reference", "lo_reference", "hi_reference"])
    write_csv(out / "figure" / "panel_b.csv",
              [r for r in cmp_rows if r["comparison"] == "drought" and r["set"] in "AB"],
              ["set", "param", "unit", "n_roots_treated", "n_roots_reference", "diff", "lo", "hi"])
    tables(out / "tables.md", wr, left, cmp_rows)
    stops = stop_rules(wr, cmp_rows)
    for s in stops:
        log(f"STOP: {s}")
    return wr, cmp_rows, tc, stops


def stop_rules(wr, cmp_rows):
    out = []
    for r in cmp_rows:
        if r["comparison"] == "drought" and r["set"] in "AB" and r["param"] == "c" and (
                r["n_roots_treated"] < 5 or r["n_roots_reference"] < 5):
            out.append(f"set {r['set']}: fewer than 5 roots per condition in the primary comparison")
    a = [r for r in wr if r["set"] == "A"]
    nf = sum(not r["fit_ok"] for r in a)
    if a and nf / len(a) > 0.20:
        out.append(f"set A: {nf} of {len(a)} fits failed (> 20 %)")
    return out


def tables(path, wr, left, cmp_rows):
    L = ["# Tables (written by scripts/bio/drought_strain_rate.py stats)", ""]
    L += ["## Windows per set and condition (fit ok / all)", "",
          "| trials | condition | A | B | C |", "| :-- | :-- | --: | --: | --: |"]
    conds = sorted({(r["experiment_type"], r["condition"]) for r in wr})
    for c in conds:
        cells = []
        for st in "ABC":
            s = [r for r in wr if r["set"] == st and (r["experiment_type"], r["condition"]) == c]
            cells.append(f"{sum(r['fit_ok'] for r in s)} / {len(s)}")
        L.append(f"| {c[0]} | {c[1]} | " + " | ".join(cells) + " |")
    L += ["", "## Roots per set and condition (with at least one successful fit)", "",
          "| trials | condition | A | B | C |", "| :-- | :-- | --: | --: | --: |"]
    for c in conds:
        cells = [str(len({r["root"] for r in wr if r["set"] == st and (r["experiment_type"], r["condition"]) == c
                          and r["fit_ok"]})) for st in "ABC"]
        L.append(f"| {c[0]} | {c[1]} | " + " | ".join(cells) + " |")
    L += ["", "## Failed fits by reason", "", "| set | reason | windows |", "| :-- | :-- | --: |"]
    for (st, why), n in sorted(Counter((r["set"], r["fail"]) for r in wr if not r["fit_ok"]).items()):
        L.append(f"| {st} | {why} | {n} |")
    L += ["", "## Windows left out of every set", "", "| reason | windows |", "| :-- | --: |"]
    L += [f"| {k} | {v} |" for k, v in sorted(left.items())]
    for name, *_ in COMPARISONS:
        L += ["", f"## {name}: treated minus reference, root means, 95 % bootstrap CI", "",
              "| param | unit | set | roots (treated, ref) | treated | reference | difference | 95 % CI |",
              "| :-- | :-- | :-- | :-- | --: | --: | --: | :-- |"]
        for p in PARAMS:
            for st in "ABC":
                r = next(r for r in cmp_rows if r["comparison"] == name and r["param"] == p and r["set"] == st)
                ci = f"[{_fmt(r['lo'])}, {_fmt(r['hi'])}]" if r["lo"] is not None else ""
                L.append(f"| {p} | {r['unit']} | {st} | {r['n_roots_treated']}, {r['n_roots_reference']} | "
                         f"{_fmt(r['mean_treated'])} | {_fmt(r['mean_reference'])} | {_fmt(r['diff'])} | {ci} |")
        L += ["", f"Shift from A to B (B minus A): estimate, CI low, CI high", "",
              "| param | estimate | CI low | CI high |", "| :-- | --: | --: | --: |"]
        for p in PARAMS:
            a, b = (next(r for r in cmp_rows if r["comparison"] == name and r["param"] == p and r["set"] == st)
                    for st in "AB")
            sh = [(b[k] - a[k]) if a[k] is not None and b[k] is not None else None for k in ("diff", "lo", "hi")]
            L.append(f"| {p} | " + " | ".join(_fmt(x) for x in sh) + " |")
    Path(path).write_text("\n".join(L) + "\n")


def figure(out=OUT, python=sys.executable):
    script = Path(out) / "figure" / "make_figure.py"
    subprocess.run([python, str(script), str(Path(out) / "figure")], check=True)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["fit", "stats", "figure", "all"])
    ap.add_argument("--cache", help="c027 track cache (read only)")
    ap.add_argument("--fits", default=str(FITS))
    ap.add_argument("--out", default=str(OUT))
    ap.add_argument("--fig-python", default=sys.executable, help="python with bokeh and selenium")
    a = ap.parse_args(argv)
    if a.cmd in ("fit", "stats", "all"):
        if not a.cache:
            ap.error("--cache is required")
        rows, left = window_sets(cache=a.cache)
        print(f"rows {Counter(r['set'] for r in rows)}; left out {dict(left)}")
        fits = run_fits(rows, a.cache, a.fits) if a.cmd in ("fit", "all") else load_fits(a.fits)
        if a.cmd in ("stats", "all"):
            _, _, _, stops = stats(rows, left, fits, a.out)
            if stops:
                return 2
    if a.cmd in ("figure", "all"):
        figure(a.out, a.fig_python)
    return 0


if __name__ == "__main__":
    sys.exit(main())
