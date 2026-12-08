# bio-result
Updated: 2026-12-07 19:07 (local)
Lane: course
Branch: wip/bio-result
Last inbox item done: 1
State: ready to merge
Now: c038 done; waiting on Andrew for the SVG export and the recovery medium-change time
Done since last update:
- figure: Bokeh PNG (1050 px = 3.5 in at 300 px/in), HTML, panel CSVs, make_figure.py in results/2026-12-07_drought_strain_rate/figure/ (0dba519 amended, pushed)
- results README, CLAUDE.md rules on biology values and paper scope, mask_bio OUT_OF_SCOPE and test, decisions, README and results index rows, running_log_pending/bio-result.md (fe89239)
- primary: drought mannitol minus control, peak position c: A -123 um [-170, -75], B -117 um [-165, -70] (29, 26 roots)
- tests: 517 passed, 11 skipped (full suite, 224 s)
Needs Andrew:
- SVG not written: Bokeh export needs a browser driver. selenium manager fails on the VM (missing DLL); a Microsoft-signed msedgedriver 158.0.4370.33 was downloaded into the biofig env folder but running it was blocked by the permission classifier. Approve running it, or rebuild the SVG from figure/make_figure.py elsewhere
- recovery medium-change time is not in the manifest or repo notes; recovery reported over the full span
- 20260721 recovery has no control-then-control roots; its 'control' is the reference of a separate 0721 comparison
