# Drought strain-rate result, accepted windows vs all windows (task c038)

Spec `docs/specs/2026-12-07_drought-strain-rate.md`; proposal `docs/proposals/2026-12-07_drought-strain-rate.md` (committed before any fit, 6db3068). Run 2026-12-07 on the VM, CPU only. No tracking, no LLM call, no cluster spend.

## Setup
- Windows and outcomes: `results/2026-11-18_integrated_run/windows.csv` (column `integrated`). Roots: `manifest/root_manifest.csv`, include yes, windows inside the usable span only
- Tracks: the cached c027 tracks, read in place. All needed tracks were in the cache; none fetched
- Sets
  - A, accepted (`accepted`, `accepted after repair`): the kept track (`final_settings`)
  - B, all windows with a base track (A plus `declined by agent`, `step_limit`, and one `paused` window with a base track): base track `st1`
  - C: windows in B and not in A
  - Left out: 58 `declined by rule` (closure not computable), 3 `paused` with no base track
- Per window: $v(s)$ from `measure/info.py` `velocity_profile` (50 µm step); least-squares fit of `richards_velocity` (shape 1), $v(s) = a\,\dfrac{g(s)-g(0)}{1-g(0)}$, $g(s) = 1/(1+e^{-b(s-c)})$. Bounds and start values in the proposal
- Parameters: plateau velocity $a$ (µm/h); peak strain-rate position $c$ (µm from the tip); peak strain rate $\dot\varepsilon_{\max} = ab/(4(1-g(0)))$ (%/h), the maximum of the fitted $dv/ds$; zone scale $1/b$ (µm)
- Fit failed: no convergence, $c$ outside $[0, s_{\max}]$, $R^2 < 0.9$, or fewer than 5 profile points
- Statistics: unit is the root (mean over its windows in the set). Treated minus reference of root means; 95 % CI by bootstrap over roots within each condition, 10,000 resamples, seed 20261207. Time course: 2 h bins by window start

## Command
```
python scripts/bio/drought_strain_rate.py all --cache <c027 track cache> --fig-python <python with bokeh>
```
- `fit` caches one line per track in `staging/c038/fits.jsonl` (git-ignored); a rerun skips fitted tracks. 1,130 tracks, about 2 min
- `stats` writes the CSVs and `tables.md`. `figure` runs `figure/make_figure.py`
- Tests: `python -m pytest -q tests/test_drought_strain_rate.py` (fit recovers $a, b, c$ of a `richards_velocity` profile within 2 %; root bootstrap CI on a toy set; no window outside a usable span is read; set membership)

## Counts
| trials | condition | windows A (fit ok / all) | B | C | roots A | B | C |
| :-- | :-- | --: | --: | --: | --: | --: | --: |
| drought | control | 272 / 272 | 289 / 293 | 17 / 21 | 26 | 26 | 10 |
| drought | mannitol | 288 / 292 | 314 / 322 | 26 / 30 | 29 | 29 | 14 |
| recovery (0721) | control | 96 / 96 | 103 / 105 | 7 / 9 | 9 | 9 | 4 |
| recovery (0727) | control then control | 42 / 42 | 48 / 48 | 6 / 6 | 6 | 6 | 3 |
| recovery | mannitol then control | 273 / 273 | 290 / 292 | 17 / 19 | 25 | 25 | 11 |
| recovery (0727) | mannitol then mannitol | 51 / 61 | 56 / 68 | 5 / 7 | 5 | 5 | 3 |

- Failed fits: A 14 of 1,036 (1.4 %), B 28 of 1,128, C 14 of 92. Reasons in `tables.md`. Most C failures put $c$ outside the tracked span
- Median $R^2$ of successful fits: 0.999 in A and in B; minimum 0.906
- No stop rule hit: the primary has 29 and 26 roots in A and in B; A failures under 20 %; no track missing

## Primary: drought, mannitol minus control, peak strain-rate position $c$
| set | roots (mannitol, control) | mannitol (µm) | control (µm) | difference (µm) | 95 % CI |
| :-- | :-- | --: | --: | --: | :-- |
| A accepted | 29, 26 | 587 | 710 | −123 | [−170, −75] |
| B all | 29, 26 | 591 | 708 | −117 | [−165, −70] |
| C declined only | 14, 10 | 617 | 775 | −158 | [−330, 42] |

- From A to B the estimate moves +5 µm and each CI bound by +5 to +6 µm
- Mannitol roots have their peak strain rate closer to the tip than control roots, over the usable span

## Secondary: drought, mannitol minus control
| param | set | difference | 95 % CI |
| :-- | :-- | --: | :-- |
| peak strain rate (%/h) | A | −4.6 | [−7.0, −2.0] |
| | B | −5.1 | [−7.5, −2.6] |
| | C | −12.2 | [−17.5, −6.6] |
| plateau velocity $a$ (µm/h) | A | −77 | [−108, −47] |
| | B | −81 | [−111, −51] |
| | C | −169 | [−223, −119] |
| zone scale $1/b$ (µm) | A | −35 | [−57, −9] |
| | B | −35 | [−59, −9] |
| | C | −61 | [−124, −4] |

- Root means (A): peak strain rate 28.4 %/h mannitol, 33.0 %/h control; $a$ 143 vs 220 µm/h; $1/b$ 133 vs 168 µm
- A to B shifts: peak −0.5 %/h, $a$ −3.9 µm/h, $1/b$ −0.1 µm. All four drought signs and CI exclusions of zero are the same in A and B

## Time course, drought, $c$ (set A, mannitol minus control, µm, 95 % CI)
| window start (h) | 0 | 2 | 4 | 6 | 8 | 10 | 12 | 14 | 16 | 18 | 20 | 22 |
| :-- | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| difference | −196 | −214 | −229 | −195 | −147 | −88 | −66 | −69 | −74 | −52 | −58 | −46 |
| CI low | −306 | −306 | −284 | −252 | −197 | −138 | −115 | −120 | −124 | −108 | −112 | −104 |
| CI high | −67 | −99 | −173 | −139 | −98 | −41 | −18 | −21 | −25 | 3 | −5 | 9 |

- Control $c$ falls from about 790-830 µm in the first 6 h to about 590 µm at 22 h; mannitol $c$ stays between about 545 and 620 µm. The gap is largest at 0-8 h and narrows after 10 h
- All parameters, sets and comparisons per bin: `timecourse.csv`

## Recovery
Medium-change time not found in the manifest or the repo's notes; recovery is over the full usable span (Needs Andrew). 20260721 has no `control then control` roots, so its `control` is the reference of a separate comparison.

| comparison | param | A difference [95 % CI] | B difference [95 % CI] |
| :-- | :-- | :-- | :-- |
| 0727 mannitol then control − control then control (13, 6 roots) | $c$ (µm) | −256 [−329, −176] | −228 [−305, −151] |
| | peak (%/h) | −7.6 [−9.3, −6.0] | −7.6 [−9.1, −6.2] |
| | $a$ (µm/h) | −111 [−154, −66] | −109 [−155, −62] |
| | $1/b$ (µm) | −45 [−74, −15] | −46 [−81, −11] |
| 0727 mannitol then mannitol − control then control (5, 6 roots) | $c$ (µm) | −214 [−288, −132] | −204 [−283, −123] |
| | peak (%/h) | −9.6 [−11.3, −7.9] | −10.0 [−11.4, −8.7] |
| | $a$ (µm/h) | −122 [−166, −78] | −121 [−167, −75] |
| | $1/b$ (µm) | −47 [−73, −18] | −43 [−77, −9] |
| 0721 mannitol then control − control (12, 9 roots) | $c$ (µm) | −173 [−236, −100] | −172 [−234, −100] |
| | peak (%/h) | −7.7 [−9.4, −5.9] | −7.6 [−9.3, −5.9] |
| | $a$ (µm/h) | −99 [−130, −66] | −99 [−131, −65] |
| | $1/b$ (µm) | −42 [−60, −22] | −41 [−61, −19] |

- The mannitol-then-mannitol group has 5 roots with a fit, the control-then-control group 6; their CIs rest on few roots
- Set C rows: `tables.md`

## What the QC changes
- On this batch, A and B give the same sign and nearly the same size for every drought and recovery difference. The largest A to B shift is 28 µm, in $c$ of 0727 mannitol then control
- The 92 windows the system declined (C) give different values: drought $a$ difference −169 µm/h in C vs −77 in A, peak −12.2 vs −4.6 %/h; C roots and windows are few, and 14 of the 92 C fits fail (vs 14 of 1,036 in A)
- A is 92 % of B, so the declined windows move root means little here. This is a measured result on this batch, not a property of the QC

## Files
- `windows_fit.csv`: one row per window and set (root, condition, window, set, settings, a, b, c, zone, peak, g0, r2, n_points, s_max, fit_ok, fail)
- `roots.csv`: root means per set; `stats.csv`: every comparison, set and parameter; `timecourse.csv`: per 2 h bin; `tables.md`: all tables
- `figure/`: `make_figure.py` (Bokeh), `panel_a.csv`, `panel_b.csv`, `drought_strain_rate.html`, `drought_strain_rate.png` (1050 px wide = 3.5 in at 300 px/in). Panel a: $c$ per window start, mannitol vs control, A solid with 95 % CI band, B dashed. Panel b: mannitol minus control for the four parameters, A and B

## Known limits
- SVG not written: Bokeh's SVG and PNG export need a browser driver, which could not be started on the VM (selenium manager fails; a downloaded driver was not run). The PNG is a headless Edge screenshot of `drought_strain_rate.html` at device scale 2 (window 525 x 500). `make_figure.py` writes SVG and PNG where a driver runs
- Peak strain rate is the maximum of the fitted tip-anchored logistic, $ab/(4(1-g(0)))$; it equals the spec's $ab/4$ when $g(0) \approx 0$. In 27 of 1,022 successful A fits $g(0) > 0.05$
- $c$ is in µm from the tip along the tracked centre chain, from the tip of the tracked span; the tracked span is 1000 px from the tip
- No ground truth for real windows: A is the set the checker and agents accepted, not a set known to be right
- Pooled drought trials (three experiments); no experiment term. Kinematics only
- Recovery medium-change time unknown; recovery reported over the full span
