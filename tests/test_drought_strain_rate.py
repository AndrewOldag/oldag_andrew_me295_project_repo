"""Drought strain-rate result (spec 2026-12-07, task c038): fit recovery, root bootstrap, usable spans."""
import csv
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts" / "bio"))
import drought_strain_rate as D  # noqa: E402
from measure.rod import richards_velocity  # noqa: E402


def test_fit_recovers_richards_profile_within_2_percent():
    for a, b, c in [(250.0, 1 / 150.0, 600.0), (120.0, 1 / 80.0, 350.0), (400.0, 1 / 250.0, 900.0)]:
        v, regr = richards_velocity(a, c, 1 / b, shape=1.0)
        s = np.arange(0.0, 2450.0 + 1e-9, 50.0)
        f = D.fit_profile(s, np.round(v(s), 1))         # the profile is rounded to 0.1 um/h, as velocity_profile does
        assert f["fit_ok"], f
        for k, t in (("a", a), ("b", b), ("c", c)):
            assert abs(f[k] - t) / t < 0.02, (k, f[k], t)
        assert abs(f["peak"] - 100 * regr(np.linspace(0, 2450, 49001)).max()) / f["peak"] < 0.02


def test_fit_failure_rule():
    s = np.arange(0.0, 1000.0, 50.0)
    flat = D.fit_profile(s, np.random.default_rng(0).normal(0, 1, len(s)))
    assert not flat["fit_ok"]
    assert not D.fit_profile(s[:4], s[:4])["fit_ok"]


def test_root_bootstrap_ci_on_toy_set():
    # windows of one root are averaged first: 3 roots per group, not 9 windows
    x, y = [1.0, 2.0, 3.0], [0.0, 0.0, 0.0]
    d, lo, hi = D.boot_diff(x, y)
    assert d == 2.0
    # all 27 equally likely resamples of x: their means span 1..3; the 2.5 and 97.5 percentiles are 1 and 3
    assert abs(lo - 1.0) < 0.35 and abs(hi - 3.0) < 0.35 and lo < d < hi
    m, lo, hi = D.boot_mean([5.0, 5.0, 5.0])
    assert (m, lo, hi) == (5.0, 5.0, 5.0)
    rows = ([dict(root="r1", condition="t", experiment="e", fit_ok=True, c=v, peak=0, a=0, zone=0) for v in (1, 2, 3)]
            + [dict(root="r2", condition="t", experiment="e", fit_ok=True, c=10, peak=0, a=0, zone=0)])
    rm = D.root_means(rows)
    assert rm["r1"]["c"] == 2.0 and rm["r1"]["n_windows"] == 3 and rm["r2"]["c"] == 10.0


def test_no_window_outside_usable_span_is_read(tmp_path):
    man = tmp_path / "manifest.csv"
    with open(man, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["id", "experiment", "experiment_type", "condition", "include", "usable_from_h", "usable_to_h"])
        w.writerow(["r1", "e", "drought", "control", "yes", "2", "10"])
        w.writerow(["r2", "e", "drought", "mannitol", "no", "0", "24"])
    win = tmp_path / "windows.csv"
    with open(win, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["window", "root", "integrated", "final_settings"])
        for wid, root in [("r1__w0-2", "r1"), ("r1__w2-4", "r1"), ("r1__w8-10", "r1"), ("r1__w10-12", "r1"),
                          ("r2__w4-6", "r2")]:
            w.writerow([wid, root, "accepted", "st1"])
    rows, left = D.window_sets(win, man, cache=None, moved=set())
    assert {r["window"] for r in rows} == {"r1__w2-4", "r1__w8-10"}
    assert left["outside usable span or not include yes"] == 3
    assert {r["set"] for r in rows} == {"A", "B"}


def test_sets_on_outcomes(tmp_path):
    man = tmp_path / "manifest.csv"
    man.write_text("id,experiment,experiment_type,condition,include,usable_from_h,usable_to_h\n"
                   "r1,e,drought,control,yes,0,24\n")
    win = tmp_path / "windows.csv"
    win.write_text("window,root,integrated,final_settings\n"
                   "r1__w0-2,r1,accepted after repair,st1_r10\n"
                   "r1__w2-4,r1,declined by agent,st1\n"
                   "r1__w4-6,r1,declined by rule,st1\n"
                   "r1__w6-8,r1,paused,\n")
    cache = tmp_path / "cache"
    cache.mkdir()
    for n in ["r1__w0-2_ft2__st1__L1000.npz", "r1__w0-2_ft2__st1_r10__L1000.npz", "r1__w2-4_ft2__st1__L1000.npz",
              "r1__w4-6_ft2__st1__L1000.npz"]:
        (cache / n).write_bytes(b"")
    rows, left = D.window_sets(win, man, cache=cache, moved=set())
    got = sorted((r["window"], r["set"], r["track"].split("__")[2]) for r in rows)
    assert got == [("r1__w0-2", "A", "st1_r10"), ("r1__w0-2", "B", "st1"),
                   ("r1__w2-4", "B", "st1"), ("r1__w2-4", "C", "st1")]
    assert left["declined by rule (closure not computable)"] == 1 and left["no base track (paused)"] == 1
