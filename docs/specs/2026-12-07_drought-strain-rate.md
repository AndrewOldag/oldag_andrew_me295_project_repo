# Spec: one strain-rate result from the drought roots, accepted windows vs all windows

From: planning account. Date: 2026-12-07. Approved by Andrew 2026-12-07. Lane: course. Session `bio-result`, branch `wip/bio-result`, task c038.

## Why
- Andrew, 2026-12-07: the final paper (due Wed 9 Dec) opens with one strain-rate result from the drought and recovery roots that the QC system makes trustworthy, and presents the QC system as the reason to believe it
- The result is computed twice: on the windows the integrated run accepted, and on all windows with a track. The difference shows what the QC changes
- Andrew, 2026-12-07: biology values (strain rate, REGR, growth zone, velocity) of real roots may now appear in the public repo and in the paper (previously masked, Andrew 2026-10-25). Earlier masked files stay as they are

## Inputs (no new tracking, no LLM calls)
- Windows and outcomes: `results/2026-11-18_integrated_run/windows.csv` (column `integrated`), roots from `manifest/root_manifest.csv`, include yes, inside usable windows only
- Tracks: the cached tracks the integrated run used. Accepted windows: the final kept track (`final_settings`). All-windows set: the base track of every window that has one (accepted, declined by agent or check); windows declined because closure was not computable or with no usable track are counted and left out
- If a needed track is not in the VM cache, fetch it from the cluster task folder through `retrack_queue.py fetch`. Do not retrack. No cluster spend is expected; any spend: stop, Needs Andrew

## Measurement, per window
1. Velocity profile $v(s)$ relative to the tip from the centre chain, as in `measure/info.py` `velocity_profile` (same step)
2. Fit the logistic velocity profile already used for synthetic rods (`measure/rod.py` `richards_velocity`, shape fixed at 1): $v(s) = \dfrac{a}{1+e^{-b(s-c)}}$, least squares, bounds fixed in the proposal before any fit. Parameters: plateau velocity $a$, peak strain-rate position $c$, peak strain rate $\dot\varepsilon_{\max} = ab/4$, zone scale $1/b$ (average $1/b$, not $b$)
3. A fit counts as failed if it does not converge, $c$ lies outside the tracked span, or $R^2 < 0.9$. Failed fits are counted per set and left out

## Comparison (fixed in the proposal before any fit is run)
- Unit: the root. A root's value is the mean over its windows in the set. Never treat windows as independent
- Primary: drought trials, mannitol minus control, difference of root means of $c$ over the usable span. 95 % CI by bootstrap over roots within each condition (10,000 resamples, seed fixed)
- Secondary, same method: $\dot\varepsilon_{\max}$, $a$, $1/b$; and the time course of each, root means per 2 h window start, mannitol vs control
- Recovery trials: the same four parameters, `mannitol then control` minus `control then control`, and `mannitol then mannitol` minus `control then control`. Take the medium-change time from the manifest or experiment records; if it cannot be found, report recovery over the full span and list it under Needs Andrew
- Every statistic is computed on (A) accepted windows and (B) all windows with a track. Also report: (C) the same statistic on the windows in B and not in A only; counts of windows and roots per set and condition; how far each estimate and CI moves from A to B
- All results are reported. The primary is the headline whether or not its CI excludes zero

## Figure (paper, one column)
- Panel a: time course of $\dot\varepsilon(s)$ peak position $c$, root mean and 95 % CI band per window start, mannitol vs control, set A; set B as a dashed line
- Panel b: primary difference with its CI, A and B side by side; secondary differences beside it
- Bokeh or iqplot only, never matplotlib. Export SVG and PNG (width 3.5 in, 300 px/in equivalent), plus the plotted data as CSV and the generating script, so the planning account can rebuild it
- Units in labels: µm for position, %/h for strain rate, µm/h for velocity

## Outputs
- Proposal `docs/proposals/2026-12-07_drought-strain-rate.md`, committed before any fit: sets, fit bounds, failure rule, statistics, seed
- `scripts/bio/drought_strain_rate.py`, one command, restartable; tests: the fit recovers $a, b, c$ of a synthetic `richards_velocity` profile within 2 %; root-level bootstrap gives the right CI on a toy set; no window outside a usable span is read
- `results/2026-12-07_drought_strain_rate/`: README (setup, command, tables for A, B, C, fit failures, counts, known limits), `windows_fit.csv` (one row per window and set: root, condition, window, set, a, b, c, peak, r2, fit_ok), `roots.csv`, `figure/`
- Repo rules for biology values (Andrew, 2026-12-07): update `CLAUDE.md` (the two rules on biology values and on the paper's scope), `scripts/mask_bio.py` (this results folder out of scope) and `tests/test_no_real_bio_values.py` so the suite passes; earlier masked files are not unmasked. Entry in `docs/decisions.md`
- Log entry, status after the proposal, after the fits and at the end

## Deadline
- Results README and figure pushed by Tue 8 Dec 12:00 local. Ready to merge then

## Stop and ask Andrew
- Fewer than 5 roots per condition in any set of the primary comparison
- More than 20 % of fits fail in set A
- More than 5 % of needed tracks missing after fetch
- Any change to the proposal after the first fit

## Limits
- No retracking, no LLM calls, no threshold or label change. VM CPU; cluster only to fetch
- Lab server: storage and relay only, no deletes
- Kinematics only. No stress, stiffness or constitutive claim
- Condition names as in the manifest only. Nothing on unpublished lines or other lab work
