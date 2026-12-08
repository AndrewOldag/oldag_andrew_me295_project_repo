## 2026-12-07 (build account, session bio-result)
- Done: spec 2026-12-07_drought-strain-rate (c038). Proposal `docs/proposals/2026-12-07_drought-strain-rate.md` before any fit (6db3068)
- Done: `scripts/bio/drought_strain_rate.py` (fit, stats, figure) and `tests/test_drought_strain_rate.py`, 5 passed. 1,130 cached c027 tracks fitted on VM CPU in about 2 min; no fetch, no tracking, no LLM call, no cluster spend
- Done: sets A 1,036 windows (14 failed fits), B 1,128 (28), C 92 (14); left out 58 declined by rule, 3 with no base track
- Done: primary, drought mannitol minus control, peak strain-rate position c: A −123 µm [−170, −75] (29, 26 roots); B −117 µm [−165, −70]. Secondary and recovery in `results/2026-12-07_drought_strain_rate/README.md`
- Done: figure (Bokeh) PNG 1050 px wide, HTML, plotted CSVs and script in `results/2026-12-07_drought_strain_rate/figure/`
- Done: CLAUDE.md rules on biology values and paper scope; `scripts/mask_bio.py` OUT_OF_SCOPE and test; decisions entries
- Demo: `python scripts/bio/drought_strain_rate.py stats --cache <c027 track cache>` rewrites the tables from the cached fits and prints the set counts
- Remaining: SVG export where a browser driver runs; recovery medium-change time from Andrew
- Bottlenecks: SVG export (browser driver on the VM; Andrew); medium-change time (Andrew)
