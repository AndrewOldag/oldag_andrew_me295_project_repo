# Proposal: one strain-rate result from the drought roots, accepted vs all windows (task c038)

Spec `docs/specs/2026-12-07_drought-strain-rate.md`. Written and committed before any fit. Session `bio-result`. Date 2026-12-07.

## Inputs
- Windows and outcomes: `results/2026-11-18_integrated_run/windows.csv`, column `integrated`
- Roots: `manifest/root_manifest.csv`, `include` yes only. A window is read only if `usable_from_h <= from_h` and `to_h <= usable_to_h` of its root; any other window is counted and skipped before its track is opened
- Tracks: the c027 VM cache (`staging/c027/tracks` of the run; path given with `--cache`). File name as in `RealRunner.cache_path`: `<window>_ft2[_wp_ref]__<settings>__L1000.npz`. `_wp_ref` where the window's batch row has `moved_copy` True (the copy the run measured), else the plain track
- Coverage checked before any fit (file names only): every window of A and B has its track in the cache. No fetch, no retrack, no cluster spend

## Sets
- A, accepted: `integrated` is `accepted` or `accepted after repair`. Track: `final_settings` (the kept track; `st1` or a remedy tag)
- B, all windows with a track: A plus `declined by agent`, `step_limit`, and `paused` windows whose base track exists. Track: the base track `st1` for every window, including those in A
- Left out of B and counted: `declined by rule` (closure not computable) and windows with no base track (`paused` without one)
- C: windows in B and not in A, base track
- Expected counts from `windows.csv` and the cache listing: A 1,036; B 1,128; C 92; left out 58 by rule, 3 with no base track

## Measurement, per window
1. $v(s)$ in µm/h on $s$ in µm from the tip: `measure/info.py` `velocity_profile(rec)`, `step_um=50` (unchanged). Points with finite $v$ only
2. Model: `measure/rod.py` `richards_velocity(a, c, 1/b, shape=1)`, i.e. $v(s) = a\,\dfrac{g(s)-g(0)}{1-g(0)}$, $g(s) = \dfrac{1}{1+e^{-b(s-c)}}$. This is the spec's logistic $a/(1+e^{-b(s-c)})$ with the tip anchor $v(0)=0$ that the synthetic rods use. For $bc \gg 1$ the two are equal
3. Least squares: `scipy.optimize.least_squares`, method `trf`, `max_nfev` 2000, residual $v_{\rm model}(s_i) - v_i$ on the profile points, unweighted
4. Bounds, with $s_{\max}$ the last profile point of the window:
   - $a \in [0, 5000]$ µm/h
   - $b \in [1/(2 s_{\max}), 0.2]$ µm⁻¹ (zone scale $1/b$ from 5 µm to $2 s_{\max}$)
   - $c \in [-s_{\max}, 2 s_{\max}]$ µm (wider than the tracked span, so the failure rule, not the bound, decides)
5. Start values (deterministic): $a_0$ = median of the last 3 profile points, clipped to $[1, 4999]$; $c_0$ = first $s$ where $v \ge a_0/2$ (linear interpolation), else $s_{\max}/2$; $b_0 = 1/(s_{\max}/10)$, clipped to the bounds
6. Reported: $a$ (µm/h), $b$ (µm⁻¹), $c$ (µm), zone scale $1/b$ (µm), peak strain rate $\dot\varepsilon_{\max}$ = maximum of the model's $dv/ds$ $= \dfrac{ab}{4(1-g(0))}$, in %/h; it equals the spec's $ab/4$ when $g(0) \approx 0$. $g(0)$ is written per window. $R^2 = 1 - SS_{\rm res}/SS_{\rm tot}$ on the profile points
7. Fit failed if any of: `least_squares` status $\le 0$ or `success` False; $c < 0$ or $c > s_{\max}$; $R^2 < 0.9$; fewer than 5 profile points. Failed fits are counted per set and condition and left out of every statistic

## Comparison
- Unit: the root. A root's value of a parameter in a set is the mean over its windows with a successful fit in that set. Windows are never treated as independent
- Bootstrap: within each condition, resample roots with replacement (10,000 resamples), mean per condition, difference; 95 % CI from the 2.5 and 97.5 percentiles. Generator `numpy.random.default_rng(20261207)`, created afresh for each statistic, so a statistic does not depend on the order in which others run
- Drought trials (experiments 20260708, 20260711, 20260714, pooled): `mannitol` minus `control`
  - Primary: $c$, root means over the usable span
  - Secondary: $\dot\varepsilon_{\max}$, $a$, $1/b$
  - Time course of each parameter: windows binned by start, $2\lfloor$`from_h`$/2\rfloor$ h. Per bin and condition, the mean over roots with a fit in the bin and its 95 % bootstrap CI over roots; per bin, the difference with its CI
- Recovery trials, same four parameters, same method:
  - 20260727: `mannitol then control` minus `control then control`; `mannitol then mannitol` minus `control then control`
  - 20260721 has no `control then control` row; its reference condition is `control`. Reported as a third comparison, 20260721 `mannitol then control` minus `control`, not pooled with 20260727
  - Medium-change time: not recorded in the manifest or in the repo's experiment notes (the manifest README says 27 Jul roots have one gap of about 40 min, "likely the transfer"). Recovery is reported over the full usable span and in the time course; the change time goes under Needs Andrew
- Every statistic is computed on A, on B and on C. Also reported: windows and roots per set and condition, failed fits per set and condition, and the shift from A to B of each estimate and each CI bound (B minus A)
- All results are reported. The primary is the headline whether or not its CI excludes zero

## Stop and ask Andrew (from the spec)
- Fewer than 5 roots per condition in A or B of the primary comparison
- More than 20 % of fits failed in A
- More than 5 % of needed tracks missing (checked: 0 missing)
- Any change to this proposal after the first fit

## Outputs
- `scripts/bio/drought_strain_rate.py`: `fit` (per window, cached in `staging/c038/fits.jsonl`; a rerun skips windows already fitted), then `stats`, `figure`. One command runs all three
- `results/2026-12-07_drought_strain_rate/`: `README.md`, `windows_fit.csv`, `roots.csv`, `stats.csv`, `timecourse.csv`, `figure/` (SVG, PNG, plotted CSV, script)
- Figure: Bokeh, never matplotlib. Panel a: $c$ per window start, mannitol vs control, A solid with CI band, B dashed. Panel b: mannitol minus control for $c$, $\dot\varepsilon_{\max}$, $a$, $1/b$, A and B side by side with CIs
