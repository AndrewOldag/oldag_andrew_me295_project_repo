# Running log

Required by the course. One entry per work session: done, remaining, bottlenecks.

## 2026-10-08
- Done: project summary final. Data uploaded to the lab server and verified. Build machine can reach the server. Shared repo created. Context files drafted
- Remaining: install Python on the build machine; Python environment on the server; install Quantum Borland there; data manifest; time one root
- Bottlenecks: cluster not reachable from the build machine directly; .imgdir count differs from root count

## 2026-10-08 (build account, session 2)
- Done: read all context files and summarized project and next steps. Miniforge 26.7.2-0 installed on the build machine and the lab server; installers checked against GitHub SHA-256 digests. Env `me295` (Python 3.12, numpy, scipy, pyyaml, pytest, anthropic 1.12.1) created on both. Added `environment.yml`, `config/models.yaml` (pinned `claude-opus-5-5`), `.env.example`, `scripts/check_api.py`, README setup section
- Remaining: Andrew sets `ANTHROPIC_API_KEY`, then run `scripts/check_api.py`. Andrew grants read access to the Quantum Borland repo, then clone it on the server and add its dependencies to the env. Confirm the remote copy is current
- Bottlenecks: Quantum Borland repo is private; neither machine has credentials. Windows Miniforge installer fails with "not writable" unless the target folder exists first
- Update, same session: Andrew added read-only access. Quantum Borland cloned on the server (HEAD 2c6cebd, 21 Aug 2026), installed in env `qb`. Its tests: 24 passed, 7 skipped (sample data not in repo). All five midline-cascade weight files load on CPU
- Remaining now: API key (Andrew's Console account shows no Billing page; likely a non-admin org seat, being checked)
- Update: Andrew pushed his Oct edits to the Quantum Borland repo (d5f1829, 8 Oct: coupling fixes, two-side pipeline, `root_kinematics/paths.py`, affine readout test). Pulled on the server. No dependency changes. Tests: 35 passed, 7 skipped (sample data absent). `paths.py` defaults to a local Windows layout; on the server set `QB_DATA_ROOT` and related variables or its config file before running
- Update: agents run through Claude Code, with no API keys (course rule). Build machine CLI signed in. One test call with `claude -p --safe-mode --model claude-opus-5-5 --json-schema ...` succeeded; `modelUsage` showed only the pinned model. Code changes wait for approval
- Done: draft root manifest. `scripts/manifest/scan_imgdirs.py` (runs on the server, reads metadata and a few frames, writes nothing in the data folders) found 192 .imgdir in 123 root positions (the earlier inventory said 118; per-folder counts disagree: 23/19/28/25/28 found vs 10/28/24/28/28). Each position has a stitched Montage folder; drought positions also have a raw two-position folder. Outputs in `data/manifest/` (git-ignored). Review app: `scripts/manifest/open_review.bat` or `python scripts/manifest/review_server.py`, saves to `data/manifest/manifest_reviewed.csv`
- Found: 27 Jul roots each have one ~40 min gap (likely the transfer). 21 Jul `test1.dir` is empty. `0714_m6` has no montage. Two 21 Jul roots labelled 3DMontage. The context note's "2-tile montage" is right: raw folders alternate between two stage x positions 2.27 mm apart, stitched into 2400x1200 montages
- Remaining: Andrew reviews the 123 roots and confirms the c/m, cc/mc/mm meanings
- Done: Andrew reviewed all 123 roots in the review app: 101 keep, 14 unsure, 8 drop. Conditions left as guessed. Notes record second roots, growth out of frame or focus, lighting and banding artifacts, and roots hitting the chamber wall late in 27 Jul runs. Saved in `data/manifest/manifest_reviewed.csv` (git-ignored)
- Done: conditions confirmed; manifest committed as `manifest/root_manifest.csv` via `scripts/manifest/export_manifest.py` (validates answers and windows). Review app gained usable-window fields and a filter for notes that mention a time limit (20 roots).
- Remaining: Andrew fills usable windows, then re-run the export

## 2026-10-09 (planning account)
- Done: this GitHub repository set as the project repository. First commit holds code, setup, the root manifest, paper digests and directions. Machine names, paths, access details and other people's comments are kept out of the repo, in a git-ignored `private/` folder
- Remaining: build account points its remote at this repository; related-work note; draft proposal
- Bottlenecks: commit history from 8 Oct is not carried over; the log entries above cover that work

## 2026-10-09 (build account, session 3)
- Done: Andrew finished usable windows in the review app. `python scripts/manifest/export_manifest.py`: 123 roots, 102 keep, 9 with a usable window (0708_c12, 0708_c3, 0711_c8, 0714_m11, 0727_cc1, cc2, cc5, cc6, cc7). Three unsure roots settled: 0711_c9 and 0714_c3 dropped, 0714_m11 kept to 18 h. Earlier the same day: review app movie player with time stamps, one frame every 15 min per root, with Set start / Set end buttons that fill the usable window (`scripts/manifest/make_scrub.py`, `review.html`)
- Done: moved to this repository. New clone next to the old one; repo-local git identity set; private context and the git-ignored `data/manifest/` copied into `private/` and `data/`, both git-ignored. Old repository not pushed to
- Done: ported `make_scrub.py` and the player version of `review.html`, which were missing here, with machine paths removed. `open_review.bat` no longer names a Python path; it uses `ME295_PYTHON`, then the `me295` conda env, then `python` on PATH
- Demo: `python scripts/manifest/review_server.py`, then open http://localhost:8295; each card plays the root with elapsed time and fills the usable window
- Remaining: the CLI agent conditions (MCP tool test under `--safe-mode` first); replace `check_api.py` and the API-key README steps
- Bottlenecks: none open. The build account's command runner blocked shell commands in this clone until Andrew allowed them
- Done: CLI condition 1, safe-mode MCP test. `python scripts/cli_probe/test_safe_mode_mcp.py --variant A` and `--variant C` (control without `--safe-mode`): both failed. No MCP server in the init event, only `StructuredOutput` listed, model reported NO_TOOL; model check passed; exit 0, 2 turns, about 2.4 s. Probe server answers MCP `initialize` by hand. Cause: the account's organization-managed settings allow only listed MCP servers. Results in `results/2026-10-09_safe_mode_mcp/`
- Remaining: decision on the agent tool interface (planning account and Andrew), then agent code
- Done: Andrew chose agents that return typed actions, executed by the orchestrator, with no MCP. Proposal for the planning account: `docs/proposals/2026-10-09_structured-action-agents.md`. Andrew asks course staff whether a project MCP server can be allowed
- Bottlenecks: local MCP tools are blocked by organization policy; needs either an administrator allowlist entry or a design without MCP

## 2026-10-09 (planning account, session 2)
- Done: reviewed the build account's six commits and the safe-mode MCP test. Approved the typed-action proposal with seven conditions, recorded in `docs/proposals/2026-10-09_structured-action-agents.md` and `docs/decisions.md`
- Demo: none; review only
- Remaining: build account runs the schema test (condition 2), then builds `agents/`; Andrew asks course staff whether a typed-action loop counts as tool use
- Bottlenecks: course staff answer on tool use
## 2026-10-09 (build account, session 4)
- Done: typed-action orchestrator, built on branch `wip/orchestrator` before the review below arrived; proposal `docs/proposals/2026-10-09_structured-action-agents.md`
- Done: `agents/launcher.py` (clean environment from a fixed list, pinned Claude Code 2.1.293, strict model check, prompt on stdin, built-in CLI tools off; the typed actions are the tool interface), `agents/actions.py` (draft fault, remedy and info lists; flat strict JSON schema; validation), `agents/orchestrator.py` (step loop, trace JSONL, step limit, stop after two failed calls), `agents/prompts/diagnostician.md`. Commit 0f2cff0 (after rebase)
- Done: `python -m pytest -q tests`: 7 passed in 0.10 s (scripted launcher, no LLM)
- Done: `scripts/check_cli.py` replaces `check_api.py`: Claude Code 2.1.293, login claude.ai (enterprise), model claude-opus-5-5, 2 turns, 1.6 s, OK. `anthropic` and `.env.example` removed; README setup uses `claude auth login`. Commit 74801a8 (after rebase)
- Done: `python scripts/demo_diagnostician.py` on a made-up task: request_info(displacement_vs_patch_radius), apply_remedy(displacement_exceeds_patch, change_frame_stride, half), accept(0.85). 3 steps, 0 failed calls, 21 s, about 3.5k input and 0.5k output tokens per step. Trace in `results/2026-10-09_demo_diagnostician/`. Commit 697d718 (after rebase)
- Demo: `python scripts/demo_diagnostician.py` prints `outcome: accept {'confidence': ...}; steps 3` and writes the trace
- Remaining: planning-account approval, then merge to main; fix the fault, remedy and info lists with a decisions entry; checker on synthetic rods; real executors for request_info and apply_remedy
- Bottlenecks: approval of the typed-action proposal (planning account); MCP allowlist question with course staff (Andrew)
- Done: planning-account review of the typed-action proposal received (approved, seven conditions). Branch rebased onto it; all seven met:
- Condition 2, schema test: `python scripts/cli_probe/test_action_schema.py`, 12 calls. `optional` 4 of 4 valid (2 turns, 3.7-4.7 s), `nullable` 4 of 4 (two calls needed 3 turns, up to 12.7 s), `union` 0 of 4 (API 400: top-level schema needs `type`). `optional` kept as default. `results/2026-10-09_action_schema/`. Commits 5639f1c, 867278b. Built after the orchestrator, not before; the review arrived after the first build
- Condition 5: launcher records a failure cause (timeout, exit_code, max_turns, schema, result_error, model_check); orchestrator logs failed steps with cause, including invalid_action. Condition 4: per-task calls, tokens and call time in the outcome and a `task_end` trace line. Commit 5639f1c
- Condition 3: `agents/views.py` builds the auditor's input without `rationale`, raw output or free-text arguments; `tests/test_views.py` checks it. Commit 60627bd
- Condition 1: README and code describe the typed actions as the agents' tool interface. Commit 1e0e2ac
- Condition 6: MCP results README corrected (`--safe-mode` disables MCP by itself; variant C shows the policy; an allowlist entry would be machine-specific) and policy confirmed with `claude mcp list` / `claude mcp get probe` (probe absent; `No MCP server named "probe"`) and the managed setting `allowManagedMcpServersOnly`. Commit 1f14abc. Condition 7: variant B removed from the MCP script. Commit 25b2d35
- Done: `python -m pytest -q tests`: 16 passed in 0.16 s. `python scripts/check_cli.py`: OK, 1.5 s. `python scripts/demo_diagnostician.py`: accept (0.9), 3 steps, 0 failed, 3 calls, 10,081 input and 1,427 output tokens, 16.1 s. Commit df38612
- Demo: `python scripts/demo_diagnostician.py` prints the outcome and per-task call totals and writes the trace
- Remaining: merged to main this session; fix the fault, remedy and info lists with a decisions entry; checker on synthetic rods; real executors for `request_info` and `apply_remedy`; call-budget estimate and approval step before any all-roots run (condition 4)
- Bottlenecks: course staff answer on whether typed actions count as tool use (Andrew)

## 2026-10-09 (planning account, session 3)
- Done: reviewed build session 4 (12 commits). Seven conditions confirmed met; `python -m pytest -q tests` gives 16 passed on a second machine. Wrote the next spec, approved by Andrew: `docs/specs/2026-10-09_checker-and-synthetic-rods.md`
- Demo: none; review and spec only
- Remaining: build account works the spec in order (branch cleanup, measurement record, synthetic rods, checker, real executors, freeze). Planning account drafts the related-work note and the draft proposal for Lab report 1 (due 16 Oct)
- Bottlenecks: course staff answer on whether typed actions count as tool use (Andrew)


## 2026-10-10 (build account, session 5)
- Done: pulled spec `docs/specs/2026-10-09_checker-and-synthetic-rods.md`. Worked items 1-4; stopped at item 4 for threshold approval
- Done: item 1. Remote `wip/orchestrator` was already gone; `git branch -r` lists `origin/main` only
- Done: agents env switched to OpenBLAS; with MKL every numpy matrix product exited Python (0xc06d007f). Commit 576ebfb
- Done: item 2. Measurement record `measure/record.py`, `docs/context/measurement_record.md`: three tracked chains, stage log, frame times, per-frame midline; strain rates from chain segment stretch, not the tracker's logistic fits. Commit 6547010. Tracker-output test with a fixture from a clean rod: `tests/test_record_tracker.py`. Commit 7e339e3
- Done: item 3, field level. `measure/rod.py`: six cases. Derived strain rates within 0.08 %/h of the analytic truth; integrated strain rate equals tip-relative base velocity to 0.01 px/h. Commit 6547010
- Done: item 3, image level. `measure/render.py`: textured rod movies in the tracker's input format, injectors for the five development faults only. `scripts/remote/qb_track.py`, `scripts/synth/run_batch.py`. Commit 4337285
- Done: item 4. Check definitions and costs in `docs/decisions.md` (rigid invariance: one extra tracker run; closure and plane sections: none). Commit 6547010; checker `checker/` in f606fb1; coverage rule in e25bb03. Definitions were worked out alongside the code, then committed before it
- Done: 70 tracker runs on the lab server, 0 failed, 6-7 s each; about 20 min wall time in total. Clean REGR error 0.40-0.44 %/h RMS, max 1.42 %/h, peak 43 %/h. Field level: 18 of 18 check outcomes as expected. `results/2026-10-10_checker_synthetic/`. Commit aebc749
- Done: proposed thresholds in `config/checker_thresholds.yaml` (status: proposed): rigid_invariance 2.0 %/h, closure 1.0 px/h, plane_sections 3.0 %/h. Not used to score anything
- Done: `python -m pytest -q tests`: 42 passed, 1.3 s
- Demo: `python scripts/synth/eval_rods.py --tracks <tracks dir> --out results/2026-10-10_checker_synthetic` prints the per-group check table; `python -m pytest -q tests` covers the field-level pass/fail table and the tracker fixture
- Remaining: Andrew approves or changes the three thresholds; decide on width_change (not detected at the injected size: 1.93-2.33 %/h against clean up to 2.36 %/h); then item 5 (real executors, runner interface, remedy-to-tracker-parameter table, `scripts/demo_slice.py`), then item 6 (freeze)
- Bottlenecks: threshold approval and the width_change decision (Andrew); course staff answer on tool use (Andrew)

## 2026-10-10 (planning account, session 4)
- Done: reviewed build session 5 (8 commits). Andrew approved the checker thresholds: rigid_invariance 2.0 %/h, closure 1.0 px/h, plane_sections 3.25 %/h (raised from the proposed 3.0). `config/checker_thresholds.yaml` marked approved, decisions logged
- Done: wrote spec `docs/specs/2026-10-10_bent-rods-width-change-rotation.md` from Andrew's answers: larger width-change injection, whole-rod rotation flagged by closure, two strongly bent clean cases. Field-level trial of the two bent cases with the existing code: plane_sections at most 0.22 %/h, the other two 0.0000
- Demo: none; review and spec only
- Remaining: build account works parts A and B of the new spec, then item 5 of the 2026-10-09 spec, with part C before item 6
- Bottlenecks: course staff answer on tool use (Andrew)

## 2026-10-10 (build account, session 5, continued)
- Done: pulled planning session 4: thresholds approved (2.0 %/h, 1.0 px/h, 3.25 %/h), spec `docs/specs/2026-10-10_bent-rods-width-change-rotation.md`. Worked parts A and B
- Done: code. `width_change_spec(kappa_inv)`, `rigid_rotation_spec(rate, pivot_offset)`, new field case `rotation_basal_pivot`, `IMAGE_EXPECTED` (rigid_rotation: closure fails), `--width-kappa-inv` and `--rotation-deg` options, test `tests/test_image_expected.py` with seed-0 fixtures. Commit 4188ad8. Threshold basis comment now 15 clean rods. Commit d1b6100
- Done: 30 tracker runs on the lab server, 0 failed, 0 frozen points; render 21 s and track 7-8 s per width run. `results/2026-10-10_width_rotation/`. Commit bb5e1f7
- Done: part A. plane_sections at curvature 1/400 (true 3.0 %/h): 4.30, 3.43, 3.55, 3 of 3 above 3.25. At 1/267 (true 4.5 %/h): 6.04, 4.98, 5.15, 3 of 3. Other checks pass. Four of six peaks at s = 40-75 px
- Done: part B. Field level: rotation_basal_pivot closure 13.96 px/h (= rate x 200 px), others 0. Image level, closure at 0.1 / 0.03 / 0.01 deg/frame: 5.58 / 1.71 / 0.57 px/h median, predicted 5.58 / 1.68 / 0.56. Slowest rate flagged: 0.03 deg/frame. 0.01 deg/frame is not flagged
- Done: `python -m pytest -q tests`: 49 passed, 1.8 s
- Demo A: `python scripts/synth/eval_rods.py --tracks <tracks dir> --out results/2026-10-10_width_rotation` writes `per_seed.md` with the plane-sections value per seed and size
- Demo B: the same command prints the closure-against-rate table (`rotation.md`); `python -m pytest -q tests/test_image_expected.py` checks rigid_rotation fails closure only at the approved thresholds
- Remaining: Andrew picks the width_change size (1/400 clears 3.25 by 0.18 %/h at worst; 1/267 by 1.73); then item 5 of the 2026-10-09 spec; part C (bent rods) before item 6
- Bottlenecks: width_change size choice (Andrew); course staff answer on tool use (Andrew)

## 2026-10-10 (build account, session 6)
- Done: width_change set to curvature 1/400 px (Andrew's choice). Commit f3afee9 went in with one failing test (end-of-chain point in the field truth comparison); fixed in cef215a
- Done: item 5 of the 2026-10-09 spec, built. Preprocessing before tracking (`measure/preprocess.py`: frame registration, midline smoothing, band mask, frame quality). Commit c6abc76
- Done: real executors `agents/executors.py`; remedy table `measure/remedies.py` and `docs/decisions.md`; info kinds `measure/info.py`; runner `measure/runner.py` (in process and remote job; config in `private/runner.yaml`, template `config/runner.example.yaml`). Commit c77ff40
- Done: `python -m pytest -q tests`: 61 passed, 2.3 s
- Done: remedy sweep, each development fault with its natural remedy, no agent, 22 tracker runs: no fault reaches three passes. displacement_exceeds_patch stride 12 -> 6 -> 3: REGR error 11.37 -> 3.87 -> 1.43 %/h; rigid_drift register_frames: closure 16.27 -> 1.26 px/h; midline_jitter smooth strong: plane_sections 35.3 -> 8.8 %/h; low_texture enlarge 2x: invariance 255 -> 65 %/h. `results/2026-10-10_demo_slice/`. Commit e62b17b
- Done: `python scripts/demo_slice.py --fault displacement_exceeds_patch`: halved stride, then five info requests and register_frames; outcome step_limit at 8 steps, 0 failed steps, 35.9k input and 3.7k output tokens, 43.7 s call time. REGR error 11.37 -> 5.51 %/h RMS. Commit e62b17b
- Demo: `python scripts/demo_slice.py --fault displacement_exceeds_patch` prints the truth, the checks and error before and after, and the outcome; writes `results/<date>_demo_slice/`
- Remaining: Andrew decides on removing `switch_midline_source` and `use_width_free_ratio` (they return "not available"); Andrew and planning decide what to do about remedies that improve but never repair a dev fault (remedy settings, the 6 h window of the stride fault, step limit); part C (bent rods) before item 6; item 6 freeze
- Bottlenecks: the two list decisions above (Andrew); course staff answer on tool use (Andrew)

## 2026-10-10 (planning account, session 4, continued)
- Done: reviewed build session 5 continued (4 commits) and session 6 (6 commits). Read the demo trace and the remedy sweep
- Done: wrote spec `docs/specs/2026-10-10_repair-criteria.md`, approach agreed by Andrew: clean rods through each remedy, fault sizes a remedy can repair, correct outcome per rod, diagnostician may repeat a working remedy. Decisions logged
- Demo: none; review and spec only
- Remaining: build account works the new spec (A, B, C, then D after Andrew approves the sizes and the tolerance), then the bent rods, then item 6
- Bottlenecks: `width_change` outcome and the two unavailable remedies (Andrew); fault sizes and tolerance once proposed (Andrew); course staff answer on tool use (Andrew)


## 2026-10-10 (build account, session 7)
- Done: Andrew's decisions applied: `switch_midline_source` removed; `use_width_free_ratio` reports centre strain rate and width-free ratio and skips plane sections. Commit 9dddf46
- Done: fault size options and a no-agent sweep runner. Commit 52e8064. Outcome categories, labels and diagnosis scoring in `measure/score.py`, one test per table row. Commit 9e6494b. Evaluation script. Commit a1a7f2c
- Done: repair-criteria sweep, parts A-C: 354 tracker runs, 0 failed, 52 min. `results/2026-10-10_repair_criteria/`. Commit 51de646
- Done: part A stop condition met: clean rods fail approved thresholds after register_frames (closure 1.05-1.22 px/h, 0 of 6), smooth_midline strong (closure about 3.0, 0 of 6), smooth_midline light (3 of 6 pass) and stride 2 (one of 6 runs fails rigid invariance at 23.2 %/h)
- Done: part B: sizes meeting the criteria: displacement_exceeds_patch 2x6 (tip speed x2, stride 6; two halvings, 3 of 3) and width_change (use_width_free_ratio, 3 of 3). No size works for rigid_drift, midline_jitter or low_texture
- Done: part C: proposed tolerance REGR RMS <= 1.0 %/h, flank-difference RMS <= 0.5 %/h. Labels written for the sizes tried
- Done: `python -m pytest -q tests`: 75 passed. An evaluation bug (stride halving counted 3 steps for 6 -> 3 -> 1) was found and fixed before the tables were committed
- Demo A, B, C: `python scripts/synth/eval_repair.py --out results/2026-10-10_repair_criteria` prints the three tables from the fetched sweep
- Remaining: Andrew decides on the part A failures (remedies that make clean rods fail: register_frames, smooth_midline); approves sizes and tolerance; then part D
- Bottlenecks: the decisions above (Andrew); course staff answer on tool use (Andrew)

## 2026-10-11 (planning account, session 5)
- Done: reviewed build session 7 (5 commits) and the repair-criteria sweep. Andrew's decisions logged: fix `register_frames` and `smooth_midline`; tolerance approved (centre 2.5 % of true peak REGR, flank difference 0.5 %/h); sizes approved for `displacement_exceeds_patch` (2x6) and `width_change` (1/400); coupled mode added as a run setting, both modes run; limits for the shared tracker machine
- Done: wrote spec `docs/specs/2026-10-11_remedy-fixes-coupled-mode-shared-compute.md`. Two rule lines added to `CLAUDE.md`
- Done: calculated, not run: the registration band (240-400 px from the tip) still holds growing tissue, band mean 0.97 px/h, against 1.1 px/h added to closure. Item 3 of the spec confirms it first
- Done: searched the tracked files for machine names, outside paths and people's names. None found
- Demo: none; review and spec only
- Remaining: build account works the new spec in order (compute limits, the two fixes, uncoupled re-run, tolerance, coupled mode, bent rods, part D code). About 610 tracker runs. Planning account drafts the related-work note and the draft proposal for Lab report 1 (due 16 Oct)
- Bottlenecks: sizes for `rigid_drift`, `midline_jitter` and a repairable `low_texture` once proposed (Andrew); tracking mode for the real movies (Andrew); course staff answer on tool use (Andrew)


## 2026-10-11 (build account, session 8)
- Done: spec `2026-10-11_remedy-fixes-coupled-mode-shared-compute.md`, items 1-5, 7 (uncoupled) and 8 (code). Item 6 stopped at the clean basis (coupled growing rods fail closure). Spec not done
- Done: item 1, shared-machine limits in `scripts/synth/sweep.py` and `measure/runner.py`. Check: 8 clean runs, 0 failed, 8.7-10.5 s each, CPU share 0.83-0.92 of a core, 504-507 MB, load 1.92 / 3.07 / 3.07 before / during / after. One-thread output equal to earlier runs to 1e-13 px. Commit b04ca85
- Done: item 2, `smooth_midline` padded by linear extrapolation (odd reflection). Translating midline unchanged to < 0.01 px (was 3.7 / 9.8 px). Commit 6064dd0
- Done: item 3, registration cause confirmed: closure 1.16 / 0.21 / 0.08 px/h at band 0.6 / 0.8 / 0.9. New band: record's REGR under 5 % of peak to the midline end, 25 px inside the frames. 6 of 6 clean pass (closure 0.09-0.16), 3 of 3 rigid_drift size 1 pass. Commit 346388c
- Done: item 4, uncoupled re-run, 216 runs. Clean: 24 of 24 pass after the fixed remedies. rigid_drift meets the criteria at all four sizes; midline_jitter and low_texture 0.2 / 0.25 at none. Proposed (not adopted): rigid_drift 0.5. Commits 9f73915, eebc229
- Done: item 5, tolerance in `config/scoring_tolerance.yaml`; part C labels unchanged. Commit 9f73915
- Done: item 6, `couple` run setting (tag `_cpl`). Coupled 9.4-9.6 s against 9.3 s per run, same memory. Clean basis coupled: 10 of 10 growing rods fail closure (1.46-1.99 px/h), REGR error 4.4-5.3 %/h; rigid_translation 5 of 5 pass. Tracker's own coupled peak 31.9 %/h against truth 43.4. Stopped. Commit eebc229
- Done: item 7, `bend_continue` and `bend_reverse` added; uncoupled 6 of 6 pass all checks. Commit eebc229
- Done: item 8, prompt rules, before-and-after check values, roll back. Commit 9d27233
- Done: `python -m pytest -q tests`: 97 passed. 356 tracker runs this session, 12 failed (report-line bug, fixed and re-run), 19 min wall in total; work space 4.46 -> 5.5 GB
- Demo 1: `python scripts/synth/fix_sweep.py start --part check`, then `status --part check` prints the preflight line, 8 runs and the end line (load, peak workers, wall time)
- Demo 2: `python -m pytest -q tests/test_preprocess.py` checks the translating midline is unchanged after both smoothing levels
- Demo 3, 4, 6, 7: `python scripts/synth/eval_fix.py --out results/2026-10-11_remedy_fixes` writes the item 3, 4, 6 and 7 tables from the fetched sweeps
- Demo 5: `python -m pytest -q tests/test_score.py` checks the tolerance just inside and outside for a clean and a 2x6 rod
- Demo 8: `python -m pytest -q tests/test_executors.py -k "roll_back or no_progress"`
- Remaining: Andrew's two answers (below); then the coupled sweeps (about 420 runs) and coupled bent rods, if continued; Andrew approves sizes; then the diagnostician runs (part D)
- Bottlenecks: whether to change the smoothing end padding, which leaves midline_jitter not repairable (Andrew); whether to continue coupled runs (Andrew); sizes for rigid_drift, midline_jitter, low_texture (Andrew); course staff answer on tool use (Andrew)

## 2026-10-11 (planning account, session 6)
- Done: reviewed build session 8 (7 commits) and `results/2026-10-11_remedy_fixes/`. Andrew's answers logged: `rigid_drift` 0.5 approved; smoothing padding changed to a fitted line; no further coupled sweeps at the default setting, a coupling-weight sweep on clean rods instead; flank tolerance from the same basis rule with the bent rods included
- Done: wrote spec `docs/specs/2026-10-11b_padding-flank-tolerance-coupling-weight.md`
- Done: reading of the coupled clean basis: peak 31.9 against 43.4 %/h but closure short by only 1.5-2.0 px/h of 60, so the profile is spread along the root and the integrated growth is nearly kept
- Demo: none; review and spec only
- Remaining: build account works the new spec in order (padding, flank tolerance, four diagnostician runs, coupling weight). About 370 tracker runs. Item 6 of the earlier spec is closed by this one. Planning account drafts the related-work note and the draft proposal for Lab report 1 (due 16 Oct)
- Bottlenecks: sizes for `midline_jitter` and a repairable `low_texture` once proposed (Andrew); tracking mode for the real movies (Andrew); course staff answer on tool use (Andrew)


## 2026-10-11 (build account, session 9)
- Done: spec `2026-10-11b_padding-flank-tolerance-coupling-weight.md`, item 1 run and stopped; item 4 done; items 2 and 3 not started. Spec not done. Spec `2026-10-11_remedy-fixes-coupled-mode-shared-compute.md` is closed by 11b (item 6 replaced by 11b item 4)
- Done: item 1, `smooth_midline` time padding by a line fitted to 3 (light) or 7 (strong) end frames, tag `ms*3`. End-frame jitter 0.97 / 0.73 of the odd-reflection value. 72 runs: clean light 6 of 6 pass, clean strong 0 of 6 (closure 1.55-1.60 px/h): stop. Cause: smoothing in image coordinates across 10.5 px stage steps; in world coordinates the net tip error is 0.00 px/h. midline_jitter: no size meets the criteria. Commit 4db4b0c
- Done: item 4, coupling weight (`couple_lambda`, `couple_mu`, defaults 2.0) x 0, 0.01, 0.03, 0.1, 0.3, 1 on 6 rod groups, 252 runs. x0 equals uncoupled. Peak growth_zone 42.4 (uncoupled) -> 30.7 %/h (x1), truth 43.4. All growing rods pass the thresholds up to x0.03. Peak loss larger at twice the tip speed at every weight
- Done: `python -m pytest -q tests`: 99 passed. 324 tracker runs, 0 failed, 11.5 min wall; load at most 6.22 on 32 cores; work space 5.42 -> 5.62 GB
- Demo 1: `python -m pytest -q tests/test_preprocess.py` (translating midline unchanged; end-frame jitter ratio); `python scripts/synth/eval_fix.py --out results/2026-10-11b_padding_tolerance_coupling --parts b_smooth` prints the clean and midline_jitter tables
- Demo 4: `python scripts/synth/eval_fix.py --out results/2026-10-11b_padding_tolerance_coupling --parts b_weight` prints the weight table, the passing range and the peak loss at 1x and 2x speed
- Remaining: Andrew's answer on smoothing in world coordinates; then item 1 re-run, item 2 (flank tolerance, about 84 runs), item 3 (4 diagnostician runs)
- Bottlenecks: smoothing in world coordinates (Andrew); midline_jitter and repairable low_texture sizes (Andrew); tracking mode for the real movies (Andrew); course staff answer on tool use (Andrew)

## 2026-10-11 (planning account, session 7)
- Done: reviewed build session 9 (2 commits), `b1_smoothing.md` and `b4_coupling_weight.md`. Andrew's answers logged: smooth in world coordinates, final change to that remedy; system uncoupled, no further coupled runs
- Done: wrote spec `docs/specs/2026-10-11c_world-coordinate-smoothing-uncoupled.md`. It also asks for a freeze list for approval
- Demo: none; review and spec only
- Remaining: build account works 11c in order (world-coordinate smoothing, items 2 and 3 of 11b, uncoupled note in the README, freeze list). About 160 tracker runs, at most 5 diagnostician runs. Planning account drafts the related-work note and the draft proposal for Lab report 1 (due 16 Oct)
- Bottlenecks: sizes for `midline_jitter` and a repairable `low_texture` if proposed (Andrew); the freeze (Andrew); course staff answer on tool use (Andrew)


## 2026-10-11 (build account, session 10)
- Done: spec `2026-10-11c_world-coordinate-smoothing-uncoupled.md`: item 1 done; item 2 run with the flank tolerance stopped (1.00 %/h, not 0.75); 5 diagnostician runs made; items 3 and 4 done. 11c and 11b not done: the flank tolerance and three questions wait for Andrew
- Done: item 1, `smooth_midline` time smoothing in world coordinates, tag `ms*4`. 72 runs: clean 12 of 12 pass light and strong; midline_jitter 0.5 px met the criteria on 3 of 3 (2 by strong). Commit 8891942
- Done: item 2 (11b item 2), bent rods through 7 remedy settings, 84 runs: strong fails plane_sections on 6 of 6 bent clean rods (3.43-4.69 %/h), so `strong` withdrawn by the 11c rule; midline_jitter then not repairable at 3 px. Basis rule gives flank tolerance 1.00 %/h (0.797 max, enlarge_patch 2x): stop. Largest centre error 2.45 % of peak
- Done: 11b item 3 plus the midline_jitter run: 5 diagnostician runs, seed 0. 1 correct outcome (low_texture decline), 2 unnecessary declines (width_change, rigid_drift), 2 step limits (displacement_exceeds_patch 2x6, midline_jitter). 0 of 5 faults named correctly. 37 steps, 159k / 18k tokens, 207 s call time
- Done: fixes found by those runs: `demo_slice.py` relative `--out` crash (summaries rebuilt by the new `--replay`, no agent call repeated); `truth_error` with no coverage; roll back counted an uncomputable check as resolved
- Done: item 3 README line (uncoupled); item 4 `docs/proposals/2026-10-11_freeze-v1.md`
- Done: `python -m pytest -q tests`: 102 passed. 156 sweep runs, 0 failed, 6.8 min wall; load at most 6.32 on 32 cores; work space 5.62 -> 5.67 GB
- Demo 1: `python -m pytest -q tests/test_preprocess.py`; `python scripts/synth/eval_fix.py --out results/2026-10-11c_world_smoothing_freeze --parts c_smooth`
- Demo 2: `python scripts/synth/eval_fix.py --out results/2026-10-11c_world_smoothing_freeze --parts c_tolerance` prints the basis rule per setting and the result 1.00 %/h
- Demo 3: `python scripts/demo_slice.py --fault rigid_drift --size 0.5 --out results/2026-10-11c_world_smoothing_freeze/diagnostician --replay` re-applies the recorded remedies and prints the outcome without an agent call
- Demo 4: `docs/proposals/2026-10-11_freeze-v1.md`
- Remaining: Andrew's answers (flank tolerance; confirm `strong` withdrawn; re-run of the low_texture diagnostician run); then labels under the tolerance, the low_texture size question, and the freeze
- Bottlenecks: flank tolerance, `strong`, the extra diagnostician run, freeze approval (Andrew); course staff answer on tool use (Andrew)

## 2026-10-12 (build account, gatekeeper session)
- Done: `scripts/hooks/pre_push_check.py`: scans commits being pushed (added or changed files at each commit, and commit messages). Rules: private blocklist, host names, IPv4 addresses, user-at-host, absolute paths, keys and tokens, .tif/.tiff/.npy/.sldy/.h5/.hdf5 files, files over 5 MB, files under private/, data/, staging/. Prints rule, commit, file and line only. Commit db2ad99
- Done: `scripts/hooks/install.sh` writes the pre-push hook; refuses to overwrite a different hook without `--force`. README setup step 6. `.gitattributes` keeps `.sh` files LF. Commit caa1f09
- Done: `tests/test_pre_push_check.py`: 29 passed (clean commit passes; one failing case per rule; blocklist match not printed; missing blocklist blocks; installed hook blocks a push to a bare repo and scans only new commits). Full suite `python -m pytest -q tests`: 131 passed
- Done: blocklist read from `private/blocklist.txt` beside the git common dir (main repo folder); temp blocklist in tests
- Done: history scan `pre_push_check.py --commits main`: 64 commits, 6.7 s, 1 hit. Commit 304a3cb, file `scripts/manifest/open_review.bat` (absolute path rule). The line was removed in 80e8a4b; 304a3cb is on origin/main. History not rewritten. The path is a conda env Python location with no account or machine name; left as is (Andrew, 2026-10-12)
- Not done: hook not installed in the shared repo. The hook runs the script from the pushing checkout; other worktrees' branches do not have it yet and would be blocked until this branch is merged
- Choice: blocklist patterns match case-insensitively (broader than the task asked); recorded in `docs/decisions.md`
- Demo: `python scripts/hooks/pre_push_check.py --commits main` prints the one hit and "64 commits scanned, 1 hits"
- Remaining: merge wip/gatekeeper to main; run `sh scripts/hooks/install.sh` in the main repo folder with the agents env active
- Bottlenecks: none; merge and hook install wait for Andrew

## 2026-10-12 (build account, diag-review session)
- Done: read the 5 diagnostician traces of build session 10 (all seed 0) against `agents/prompts/diagnostician.md`, `agents/actions.py`, `measure/info.py`, `checker/checks.py`, `agents/executors.py`. No code changed. 0 diagnostician calls; no `--replay` run (traces were enough)
- Done: `docs/proposals/2026-10-12_diagnostician-misses.md`. Per run: true fault, info asked, answers, fault named, first divergence
- Result: terminal fault correct 0 of 5; correct outcome 1 of 5 (low_texture decline); true fault named in a remedy 2 of 5 (displacement_exceeds_patch step 2, midline_jitter steps 3 and 8)
- Result: causes: a (missing measurement) 2: width_change (no width in any info kind; the "osmotic treatment" rule cannot fire, the task has no treatment field), low_texture (frame_quality has no reference). b (prompt led away) 3: rigid_drift, displacement_exceeds_patch, midline_jitter. c (step limit) 0: the two step-limit runs needed 4-5 and 3-4 steps. d 0; one flag on the midline_jitter label under a 1.00 %/h flank tolerance
- Result: one belief drives 3 misses: the agent reads "rigid-body invariance" as a drift test. The check adds a known rigid motion; unlogged drift passes it and fails closure
- Proposals P1-P5 (prompt wording for b, one info field each for a). All change a proposed freeze item: listed as needs Andrew before the freeze. Scoring seeds proposed: seed 0 development only; seeds 1-2 held out (10 runs, labels exist)
- Done: `python -m pytest -q tests`: 131 passed
- Demo: `docs/proposals/2026-10-12_diagnostician-misses.md`, summary table at the top
- Remaining: Andrew's answers on P1-P5 and the seeds; then apply the approved changes before the freeze; score on seeds 1-2
- Bottlenecks: P1-P5 approval, held-out seeds, frame_quality reference for real movies (Andrew)

## 2026-10-12 (build account, baselines session)
- Done: remedy tree written and committed before any run: `docs/proposals/2026-10-12_remedy-tree.md`, commit ea95149. Uses only freeze-list remedies, pass or fail of the approved checks, the 3/4 roll-back rule and step limit 8. No new remedy or threshold needed
- Done: `agents/baselines.py`: fixed-parameter script (base run, checks recorded not acted on, accept) and remedy tree. Both act on the diagnostician's `Slice` and return its `Outcome`; trace lines in the orchestrator format. `tests/test_baselines.py`: 7 tests. Commit 720f7da
- Done: `scripts/synth/baselines.py` runs both in rounds from a local cache; each round's missing tracker runs go out as one sweep (`sweep.py` lock and limits; refuses while another sweep runs, and past 200 runs). `scripts/synth/eval_baselines.py` scores summaries with `measure/score.py` unchanged against the freeze labels. README section and two decisions entries. Commits 720f7da, 8dcba30
- Done: 5 rounds, 108 tracker runs, 0 failed, 472 s sweep wall time; load at most 5.03 on 32 cores; work space 5.67 -> 5.83 GB. No round found the lock held
- Done: results in `results/2026-10-12_baselines/` (commit 9a2cc03). Correct outcomes: script 6 of 15, remedy tree 15 of 15, diagnostician 1 of 5 (seed 0 runs of 2026-10-11, rescored with the same code; categories unchanged)
- Done: script: 3 false_accept displacement_exceeds_patch, 3 false_accept low_texture, 2 false_accept and 1 good_report midline_jitter, 3 good_report each for width_change and rigid_drift (accepts with checks failing; the base measurement is within tolerance)
- Done: tree: 57 steps, 42 remedies applied, 20 roll backs, at most 5 steps, no step limit. Its fault naming (15 of 15) follows from its lists, not from diagnosis
- Found: `diagnosis_correct` on the last `apply_remedy` gives the diagnostician 1 of 5 (midline_jitter, step-limit run); the 2026-10-11 log says 0 of 5
- Found: the midline_jitter script result depends on the open flank tolerance: at 0.5 %/h 2 false accepts, at 1.00 all 3 good_report
- Note: the freeze is still a proposal; the table is scored against it as written. `python -m pytest -q tests`: 138 passed
- Demo: `python scripts/synth/eval_baselines.py --runs results/2026-10-12_baselines/runs --agent-runs results/2026-10-11c_world_smoothing_freeze/diagnostician --out results/2026-10-12_baselines` prints the fault x method table and totals (needs `staging/tracks_baselines/` for the truth)
- Remaining: merge wip/baselines; re-score after the freeze is approved (flank tolerance); single-agent baseline after the freeze; diagnostician seeds 1-2 for a like-for-like comparison
- Bottlenecks: freeze approval and flank tolerance (Andrew). Shared remote code directory: every sweep start syncs this checkout's `measure/` and `scripts/` there, so parallel sessions with different code can overwrite each other's code mid-sweep (Andrew, to decide)

## 2026-10-12 (build account, lab-report-1 session)
- Done: draft `docs/reports/2026-10-16_lab-report-1.md` from `docs/reports/TEMPLATE.md`: repository, progress, demo, next two weeks, related-work note, draft proposal. Numbers taken from the log and results READMEs, each with its commit hash
- Done: related-work note part 2 (setting) cites KymoRod, PatchTrack, Chavarria-Krauser 2008, Krupar 2026, plus Youssef 2018, Platre 2024 and the kinematics papers, all from the digests. No tracker comparison
- Found: the digests hold no paper on agent systems, so part 1 has no citations. It is an outline marked [ANDREW], with a to-read list of 9 papers (references from memory, not checked)
- Not done: README run steps not re-run (no conda on PATH in this session). Report cites the last logged suite result, 131 passed
- Demo: open `docs/reports/2026-10-16_lab-report-1.md`; [ANDREW] marks show what Andrew must write or decide
- Remaining: Andrew reads and digests 2-3 agent-systems papers, writes part 1; fills the [ANDREW] marks (README check date, research question, intended users, root count 118 vs 123/102, demo choice, next-steps order); confirms pre-push hook install
- Bottlenecks: agent-systems reading (Andrew)

## 2026-10-12 (planning account, freeze decisions spec)
- Done: wrote spec `docs/specs/2026-10-12_freeze-decisions-diagnostician-fixes.md` from Andrew's decisions on the open items of freeze v1, the session 10 questions and P1-P5. Committed on wip/freeze-v2 (769d97f)
- Decisions in it: flank tolerance 1.00 %/h; `strong` withdrawn; midline_jitter 3 px and low_texture 0.03 are declines; P1-P5 approved; scoring seeds 1-5, seed 0 development only; freeze approved from v2, not v1
- Demo: none; spec only
- Remaining: build account works the spec in order (done on wip/freeze-v2, entry below)
- Bottlenecks: `frame_quality` reference for real movies (Andrew)

## 2026-10-12 (build account, freeze-v2 session)
- Start: spec `docs/specs/2026-10-12_freeze-decisions-diagnostician-fixes.md` was not in Git (683a6d1 logged the miss). Andrew pasted the text; saved and committed alone as given (769d97f). Spec worked in order, items 1-6; done. No stop condition hit
- Done, item 1 (9ef68f1): 9 decision lines in `docs/decisions.md`; `config/scoring_tolerance.yaml` flank difference 1.00 %/h. `strong` already absent from `REMEDIES` and `describe()`; `measure/remedies.py` accepted any `smooth_midline` setting and now rejects all but `light`; test `test_smooth_midline_strong_rejected`
- Done, item 1: seeds 0-2 labels recomputed from existing runs under 0.5 and 1.00 %/h (`scripts/synth/eval_freeze.py --parts relabel`): 15 rods, 36 runs, 0 tracker runs; no label changes (`results/2026-10-12_freeze_v2/item1_labels.md`)
- Done, item 2 (f4f9a74): `config/scoring_seeds.yaml`: development [0], scoring [1, 2, 3, 4, 5]
- Done, item 3 (2a5baa5): seeds 3-5 labelled tracker only, `scripts/synth/freeze_sweep.py` parts seeds35 and seeds35_reg. 66 tracker runs (spec estimate 105-150; `strong` not run, width_change needs one run), 0 failed, 316 s sweep wall time, peak 4 workers, load 1 min max 5.44 on 32 cores, work space 6.7 -> 7.28 GB. No seed 3-5 label differs from seeds 0-2 (`item3_seeds35.md`)
- Done, item 4 (5b896cb): P1-P5 as written. Prompt lines; `stage_log_summary` closure residual per hour at moves and elsewhere; `velocity_profile` flank spacing rate and its largest absolute value; `frame_quality` reference (`config/frame_quality_reference.yaml`: contrast median 0.193, lowest 0.155; focus 0.090, 0.073; 45 frames of the 15 clean basis rods); `settings_left` "no further setting" note in remedy results. `tests/test_info_p1_p5.py`, 5 tests; 4 seed-0 tracker outputs added as fixtures
- Done, item 5 (a3a0dbf): `docs/proposals/2026-10-12_freeze-v2.md`. Open: real-movie `frame_quality` reference only
- Done, item 6 (da93690): development check, seed 0, 5 diagnostician runs (not a score): 5 of 5 correct outcomes, 5 of 5 terminal faults correct (build session 10: 1 of 5, 0 of 5). 28 steps, 124k input and 13k output tokens, 148 s call time, Claude Code 2.1.293. Table in `results/2026-10-12_freeze_v2/README.md`
- Done: `python -m pytest -q tests`: 137 passed
- Setup, not tracked: the worktree reaches `staging/tracks`, `staging/tracks_2026-10-11` and `private/` through directory links to the main checkout. New seed 3-5 outputs are in this worktree's `staging/tracks_2026-10-12/`
- Demo: `python scripts/synth/eval_freeze.py --out results/2026-10-12_freeze_v2 --parts relabel seeds35` prints both label tables and "Labels that change: none"
- Done: freeze v2 approved by Andrew, 2026-10-12. Recorded in the proposal header and `docs/decisions.md`. Not tagged
- Remaining: merge wip/freeze-v2; then the scored runs on seeds 1-5 (25 runs), as a new spec
- Bottlenecks: the real-movie `frame_quality` reference (Andrew)

## 2026-10-12 (build account, held-out faults session)
- Done: `measure/render_heldout.py`: injectors for second_root, fast_rotation, bad_stage_correction (agent fault names with no injector) and flank_swap, partial_occlusion (new). Same interface as `measure/render.py`; `make_rod.py` renders them. Commit 8109764
- Done: `tests/test_render_heldout.py`: 14 passed (each injector changes the movie only where it should; size 0 equals `render.render` exactly). Full suite `python -m pytest -q tests`: 145 passed
- Done: `scripts/synth/heldout_sweep.py`, checker only, no agent, own code directory on the tracker machine, same sweep lock. Commit d9a631c
- Done: sweep, growth_zone seeds 0-2, 9 sizes, 54 tracker runs, 0 failed, 204 s wall, 4 workers; waited 245 s for the baselines sweep's lock; load 4.30 -> 5.63 max -> 4.99 on 32 cores; work space 5.83 -> 6.70 GB
- Result: checker fails 3 of 3 at second_root 30 px (15 px: 0 of 3), fast_rotation 2 and 4 deg/frame, bad_stage_correction 3 and 10 px, flank_swap 0.5, partial_occlusion 20 and 30 px. `results/2026-10-12_heldout_faults/checker_sizes.md`
- Proposed sizes (smallest failing 3 of 3): second_root 30, fast_rotation 2, bad_stage_correction 3, flank_swap 0.5, partial_occlusion 20. Not used in any scored run. `docs/proposals/2026-10-12_heldout-faults.md`
- Demo: `python scripts/synth/heldout_sweep.py eval --out results/2026-10-12_heldout_faults` (after `fetch`) prints the per-fault table of seeds failing the checker
- Remaining: Andrew approves sizes, names and outcomes; then the remedy label sweep (about 90 runs, no agent); then merge at the freeze
- Bottlenecks: size, name and outcome approval (Andrew); branch not merged until the freeze (Andrew)

## 2026-10-12 (build account, scored-v1 session)
- Start: spec `docs/specs/2026-10-12b_heldout-labels-single-agent-scored-runs.md` pasted by Andrew; saved and committed alone (8d2cda7). Branch wip/scored-v1 from main 5b64897. Items 1-7 done in order
- Done, item 1 (625b461): code syncs to `<code_dir>/<branch with / replaced by _>` (`measure/runner.py`, `branch_code_dir`; detached HEAD refused). Held-out sweep's `_heldout` suffix removed. Work directory, sweep lock and 10 GB limit unchanged. `tests/test_runner_code_dir.py`, 6 tests
- Coordinator: merge item 1 (625b461) to main early, so later branches pick it up
- For Andrew: old code copies left in place on the tracker machine, not deleted: the shared copy at `code_dir` itself and `<code_dir>_heldout` (`code_dir` in `private/runner.yaml`)
- Done, item 2: tag `freeze-v2` on main 5b64897, pushed
- Done, item 3 (1e5e2c2): `scripts/synth/heldout_labels.py`. 84 tracker runs, 0 failed, 212 s sweep wall, 4 workers, load at most 5.71 on 32 cores. Labels: second_root, fast_rotation, flank_swap, partial_occlusion not repairable 3 of 3; bad_stage_correction repairable (register_frames) 3 of 3. `results/2026-10-12b_heldout_labels/`
- Found: fast_rotation label differs from the proposal (accept after register_frames): register_frames leaves all checks failing; correct outcome decline. Label wins; size unchanged
- Found: `use_width_free_ratio` (not a fitting state) on second_root passes the other two checks with a good centre on 3 of 3. Label kept from fitting states, as for the development labels. For Andrew
- Item 4: stopped and asked (the `check_report` info kind, remedy results and the prompt carry checker output). Andrew chose: check_report listed, answered not available; remedy results give the change only; no roll back; one prompt sentence replaced; no check value in any message, with a test
- Done, item 4: definition `docs/proposals/2026-10-12_single-agent-baseline.md` (51f1598, before any run). `BlindSlice` in `agents/executors.py`, `agents/prompts/single_agent.md`, `single_agent` entry in `config/models.yaml` equal to the diagnostician's (4192747). `tests/test_single_agent.py`, 5 tests; the leak test also flags the diagnostician's view when pointed at it
- Done, items 5-6 (c9d5a0c harness, f2b727e results): `scripts/synth/scored_v1.py`. 160 runs: 4 methods x (25 dev + 15 held-out). 80 agent runs, 0 harness errors, 0 orchestrator errors. All runs record freeze-v2 and commit c9d5a0c; Claude Code 2.1.293
- Done: tracker runs for the scored runs: 96 in 9 sweep rounds (0 failed, 445 s wall, load at most 4.73), 22 as single jobs from agent runs. Spec total 202 tracker runs, 657 s sweep wall time
- Result, dev seeds 1-5, correct of 25: script 10, remedy tree 24, diagnostician 24, single agent 11. False accepts: script 10, others 0. Not reported (step limit): diagnostician 1, single agent 13
- Result, held-out seeds 0-2, correct of 15: script 3, remedy tree 9, diagnostician 11, single agent 7. False accepts: script 12, tree 3 (partial_occlusion), agents 0. Terminal fault correct: tree 1, diagnostician 3, single agent 1
- Result: second_root: tree, diagnostician and single agent applied the width-free ratio, named width_change and accepted a good centre on 3 of 3 each; counted neither correct nor false accept under the label
- Result, both sets, per run mean: diagnostician 5.25 steps, 23.0k tokens in, 2.7k out, 31.6 s call time; single agent 6.8 steps, 28.4k, 3.3k, 38.8 s. Totals 0.92M and 1.14M tokens in
- Done, item 7 (30b78e1): `results/2026-10-12b_scored_v1/README.md`, `table_dev.md`, `table_heldout.md`, `scores.json`. Lab report 1 root-count mark replaced as the spec gives it
- Done: `python -m pytest -q tests`: 169 passed
- Setup, not tracked: worktree links to `private/` and the staging caches of the main checkout and the baselines, freeze-v2 and held-out worktrees
- Demo: `python scripts/synth/scored_v1.py eval` prints both method x fault tables and totals (needs the staging caches for the truth)
- Remaining: merge item 1 early, then the branch; Andrew decides whether the width-free ratio is a label state for second_root (changes 9 runs from uncounted to correct); auditor next
- Bottlenecks: second_root label question (Andrew); real-movie `frame_quality` reference (Andrew)

## 2026-10-13 (build account, auditor-v1 session)
- Start: inbox item 1, Task A of spec `docs/specs/2026-10-13_auditor-v1-real-frame-quality-labels.md`. Branch wip/auditor-v1 from main bc8d9ed
- Setup, not tracked: worktree `staging/` links (junctions) to the scored runs' caches in the main checkout and the freeze-v2, baselines, held-out and scored-v1 worktrees; read only
- Done (99d70bd): definition `docs/proposals/2026-10-13_auditor-v1.md`, committed before any auditor run. `audit/view.py` (view from an allow-list, field summaries, robust z), `audit/rule.py`, `audit/llm.py` (actions through the unchanged orchestrator), `agents/prompts/auditor.md`, `scripts/synth/auditor_v1.py`; auditor step limit 20 in `config/models.yaml`; `tests/test_auditor.py`, 18 tests including the sentinel leak test
- Done: all 160 final records found in the cache; 0 tracker runs
- Done (d15db20): 8 batch views and rule auditor. Rule flags false accepts dev 10 / 10, held-out 15 / 15; good reports flagged dev tree 6 / 14, diagnostician 7 / 15, held-out 5 / 11
- Done: LLM auditor dev, 3 prompt rounds x 4 batches, 12 runs (b1055da, aa8483a, 23d93ef). Good reports flagged, tree 4 -> 0 -> 0 / 14, diagnostician 7 -> 5 -> 0 / 15, single agent 5 -> 0 -> 5 / 6; script 10 / 10 false accepts and 15 / 15 good reports flagged every round
- Done (46a9d6f): held-out, prompt aa8483a, 4 batches x 3, 12 runs, no change between runs (one system prompt hash over 74 model calls). False accepts flagged 14 / 15 in each run (rule 15 / 15); good reports flagged 7, 5, 5 / 11 (rule 5 / 11); alt_repair 0 / 9 (rule 0 / 9)
- Result: LLM miss on held-out: remedy tree partial_occlusion s1 (checks pass, normal shape, REGR peak z 6.7), cleared 3 of 3 under the round 2 prompt rule that a peak unlike the batch with a normal shape is a faster root
- Result: 24 LLM auditor runs, all ended with report, 0 undecided, 0 errors; mean 80.2k tokens in and 48.6 s call time per dev run, 68.2k and 45.0 s per held-out run
- Found: dev round 1 runs record commit 8a01264, a status commit made while they ran; code and prompt as 99d70bd
- Found: pre-push hook reads a dotted module import in `audit/view.py` as a host name; import changed to `from measure import info`
- Done: `python -m pytest -q tests`: 187 passed
- Demo: `python scripts/synth/auditor_v1.py eval` prints both auditors' scores per batch and per run and writes `results/2026-10-13_auditor_v1/scores.md`
- Remaining: Andrew: z cutoff 3, MAD-0 fallback, statistics over all runs, run id lists in flag and clear; then merge. Next: flank-spacing rate in the view; control vs stressed on real movies
- Bottlenecks: merge needs the scored-v1 worktree's caches kept (coordinator, Andrew); provisional choices (Andrew)

## 2026-10-13 (build account, session fq-real)
- Done: Task B1-B3 of spec 2026-10-13 (real-movie frame-quality labeling set), branch wip/fq-real
- B1: 30 windows of 1 h, ids fq01-fq30 in shuffled order: 20 control roots with include yes inside usable hours, 10 likely poor (notes on lighting, focus, dark region, banding, artifacts). Experiments 0708/0711/0714/0721/0727: 6/5/8/7/4 windows. Start hours 1.7-21.7 h. List in the git-ignored private folder
- B1 deviation: 0727 has 2 control roots with include yes and no image-problem note, so it gives 2 clean-candidate windows; 0714 and 0721 give 5 each instead of 4
- B2: 90 frames (start, middle, end of each hour) from the montage image folders, read-only on the lab server: copied at nice 19, ionice idle, 40 Mbit/s cap, load checked before each window (1 min load 0.3-0.7 of 32 cores), no other transfer running. Nothing written, moved or deleted on the server
- B2: frame step inside the windows 90-114 s; no window crosses an acquisition gap
- B2: set in staging/fq_real_labeling/ (git-ignored): frames/ (90 .npy, 12-bit, 1200 x 2280 px), view/ (30 PNG, 3 frames stacked, 12-bit range mapped to 8-bit, no auto-levels, downscaled 3x), labels.csv (30 rows, label empty), HOW_TO_LABEL.txt. 530 MB on disk (cap 5 GB)
- B3: frame_quality (texture_contrast, focus) for all 90 frames with measure.preprocess.frame_quality, band radius 45 px as in qb_track.py. Values in the private folder, not in view/ or labels.csv
- B3: no midline source exists yet for real movies, so the band follows a medial ridge of a dark-root segmentation (Gaussian 4 px, below 0.85 x smoothed background, largest component). Overlays checked by eye: the band covers the root in all 30 windows; 2-3 windows pick up small dark blobs at the image edge
- B3: all 90 real frames are below the synthetic lowest on both measures (synthetic lowest 0.155 and 0.073). Under B4 as written, any window Andrew labels clean will hit the stop condition "clean window below the synthetic lowest"
- Demo: open staging/fq_real_labeling/view/fq01.png; labels go in staging/fq_real_labeling/labels.csv
- Remaining: Andrew labels the 30 windows; then B4 (reference, separation, real: section in config/frame_quality_reference.yaml, measure/info.py picks real or synthetic reference, tests)
- Bottlenecks: labels (Andrew); midline source for the real band and the B4 synthetic-lowest stop rule (Andrew, see status)

## 2026-10-13 (build account, session fq-real, inbox items 2-4)
- Done: checked all 30 windows against the usable-window rule (CLAUDE.md, 2026-10-13). 7 broke it, all with include not yes (unsure or no); none were outside usable hours
- Replaced fq03, fq10, fq19, fq23, fq25, fq27, fq28 with fq31-fq37: likely-poor windows from include-yes roots inside usable hours, picked from manifest notes (weird lighting, second root entering, chamber edge in the image). 21 frames pulled read-only as before; frame step 96-111 s, no acquisition gap
- Replaced windows removed from staging/fq_real_labeling/ on the VM (frames/, view/) and from labels.csv. No labels had been written
- Fixed: labels.csv had held only fq01-fq04 since the first build (written while the pull was still running, then not rewritten). Now 30 rows, labels empty
- Set now: 30 windows, 90 frames, 530 MB. Experiments 0708/0711/0714/0721/0727: 4/4/5/8/9. 20 clean candidates, 10 likely poor. The likely-poor windows now come mostly from 0721 and 0727, where the include-yes roots with image-problem notes are
- Band: the dark border of some frames joined edge blobs to the root mask (band off the root in 4 windows). A 5 px border is now cleared before the largest component is taken. Values recomputed for all 90 frames; all 30 overlays checked by eye
- Band after the fix: on the root in 29 windows; in 1 window it runs past the tip and widens in a dark patch. In 2 windows the basal root under a bubble is not covered (band stays on the root)
- Planning decisions taken in: segmentation band used now, real reference marked provisional in config at B4; B4 stop rule "clean window below the synthetic lowest" dropped, clean vs not_clean separation check kept
- Demo: open staging/fq_real_labeling/view/fq31.png; labels go in staging/fq_real_labeling/labels.csv (30 rows)
- Remaining: Andrew labels the 30 windows; then B4
- Bottlenecks: labels (Andrew)

## 2026-10-13 (build account, session fq-real, B4 stopped)
- Done: Andrew labelled the 30 windows: 24 clean, 5 unsure, 1 not_clean. fq34 left out on Andrew's instruction (band runs past the tip); it is labelled unsure, so it was out anyway
- Real reference candidate, 24 clean windows, 72 frames, provisional band: texture_contrast median 0.0648, lowest 0.0439; focus median 0.0286, lowest 0.0213
- Separation check failed: the one not_clean window (fq12, bad lighting and debris) is above the clean lowest on both measures in all 3 frames (texture_contrast 0.070-0.073, focus 0.029-0.031), and above the clean median
- Stopped per spec B4. config/frame_quality_reference.yaml and measure/info.py not changed
- Demo: none new; labels in staging/fq_real_labeling/labels.csv (VM)
- Remaining: Andrew decides how to proceed (see status)
- Bottlenecks: decision on the failed separation check (Andrew)

## 2026-10-13 (build account, session fq-real, B4 done, inbox item 5)
- Done: real frame_quality reference written, provisional (planning option a): `real:` section in config/frame_quality_reference.yaml, 24 clean windows, 72 frames: texture_contrast median 0.0648, lowest 0.0439; focus median 0.0286, lowest 0.0213. Limits in config and docs/decisions.md: marks low texture and blur, not uneven lighting or debris; one not_clean window cannot test separation
- Done: measure/info.py frame_quality_reference(rec): real reference when settings movie is real, synthetic otherwise; qb_track.py --movie (default synthetic) writes the setting. Synthetic output unchanged
- Done: tests/test_frame_quality_reference.py (3 tests: synthetic unchanged, real for movie real, real section provisional). Full suite 172 passed, 0 skipped, 87 s
- Demo: `python -m pytest -q tests/test_frame_quality_reference.py` prints 3 passed
- Remaining: coordinator merges wip/fq-real; staged frames in staging/fq_real_labeling/ stay on the VM until Andrew says to delete them; recompute the real reference with the real-tracking midline source when it exists
- Bottlenecks: none

## 2026-10-16 (build account, session vm-backup)
- Done: VM backup before the 15:00 wipe, per the planning spec of 2026-10-16. Destination: lab server, backup folder (see private/)
- Stopped check: no sweep running; slice sweep.lock from 2026-10-14 is stale (its process is gone), left in place. 5 Claude Code processes, 0 python processes on the VM; none killed
- Course repo: all 10 worktrees clean, nothing to commit; every branch already on origin; tag freeze-v2 already on origin. Pre-push hook blocked nothing
- Heads: main 8759d4f, heldout/faults fe7dda1, wip/auditor-v1 cb7f65f, wip/auditor-v1b 1c55763, wip/baselines ffaacf5, wip/diag-review 55edff8, wip/fq-real 149ff37, wip/freeze-v2 5593c65, wip/gatekeeper 52600c0, wip/lab-report-1 d911c6a, wip/scored-v1 5562438; tag freeze-v2 6a68610
- Course lane: me295-all.bundle (3.1 MB, all refs), planning-clone bundle (0.2 MB, main 52c1f80), me295-nongit.tar.gz (1.14 GB: private/, data/, staging/ incl. tracks .npz/.npy 917 MB, worktree staging/, one ignored results file, .claude settings/skills/projects, env exports, pip freeze, Python versions, access config)
- Research lane: tracker repo bundle (124 MB; 1 local commit not pushed, no remote, kept in bundle per Andrew) and working-files tarball (219 MB). Contents listed in RESTORE.md in the backup folder, not here
- Left out: *.tif, *.tiff, *.sldy (raw frames, re-pulled later against checksums); access keys; Claude caches and telemetry. Not present on the VM: the lit-review folder, crontab, docs/running_log_pending/
- Verified on the server: sha256sum -c 5 of 5 OK; each bundle cloned and fsck clean, branch hashes match. Clones left in the backup folder's _verify/ for Andrew to delete (CLAUDE.md: no server deletes)
- Deviation: the VM has no rsync. Files were piped to a nice/ionice receiver on the server. The 1.14 GB tarball ran at 74 MB/s for 15 s, above the 50 MB/s limit; other files under 54 MB/s. Server 1-min load 2.2 of 32 before the copy
- Demo: on the server, `sha256sum -c SHA256SUMS` in course/ and research/ prints OK for each file
- Remaining: after rebuild, follow RESTORE.md; push the tracker commit to its remote; Andrew deletes _verify/
- Bottlenecks: none

## 2026-10-16 (build account, session vm-setup)
- Done: spec saved as `docs/specs/2026-10-16_vm-setup.md` (08d7302); locations outside the repo named by role, key in `private/paths.md`
- Done, item 1 restore check: all 11 branches and tag freeze-v2 match the 2026-10-16 backup log; main 41f75b3 is 8759d4f plus two log commits. Backup archives: sha256sum -c 5 of 5 OK on the VM copy; SHA256SUMS identical to the server copy
- Done, item 1: restored files checked per file against the backup tarballs: private/ 21 of 21, gate2 review folder 43 of 43, gate2 24 of 24, gate2_work 503 of 503 match. Extra files only raw .tiff frames (left out of the backup by design) and .git/__pycache__
- Item 1, missing: the lit-review folder. It was not on the VM before the wipe either (backup log)
- Done, item 1: pre-push hook installed; `pytest tests/test_pre_push_check.py` 29 passed
- Done, item 2 task board (00da4f4): `tasks/` with format in `tasks/README.md`; `scripts/board.py` (table; `--html` page outside every git repo; stale after 30 min in working; rejects a research lane in `tasks/`); `tests/test_board.py` 8 passed. Locations in `private/board.conf`
- Done, item 2: open items of the 2026-10-12 specs as c002 (real frame_quality reference, blocked), c003 (old server code copies, Andrew, end of project), c004 (Lab report 1 marks, 9 left); this session c001; c005 (backup deletes, decided: never). Research folder holds 2 tasks (outside the repo)
- Done, item 3 (129b1a5): resume rules and Agent View worktree rule in CLAUDE.md; `.claude/worktrees/` in `.gitignore`; `scripts/ops/heartbeat.sh`, `backup_vm.sh`, `hidden.vbs`, `install_schedule.ps1`; `config/backup.example.conf`; `tests/test_ops.py`. Windows scheduled tasks, not cron (no cron on the VM)
- Done, item 3: backup tested by hand as `2026-10-16_test`: build 7 min, course 1.1 GB, research 328 MB, sent in 53 s (about 28 MB/s, cap 40), sha256sum -c on the server 5 of 5 OK (script and by hand), local stage removed
- Changed by Andrew: the backup never deletes on the lab server (pruning code removed; test fails on any server rm, mv, rsync or find); no scheduled backup (me295-backup unregistered; script by hand only)
- Done: heartbeat installed by Andrew with -S4U from an elevated shell; run at 18:10 under S4U, result 0; no gap so far. S4U server check: a scheduled backup run reached the server and stopped on the existing 2026-10-16 folder, as designed
- Done: 9 old sibling worktrees removed (all clean, merged into origin/main, equal to origin; branches kept; no --force). 16 junctions unlinked first, targets kept (private/ 18 entries before and after). Caches moved into the main checkout's staging/: tracks_baselines 124 files, tracks_2026-10-12 81, tracks_heldout 81, tracks_heldout_labels 99, tracks_scored_v1 142; id_map.json into results/2026-10-13_auditor_v1/
- Checked: all 8 auditor batch views (dev 4 x 25 runs, held-out 4 x 15) rebuild from the main checkout's caches and equal the committed views
- Tests: full suite 203 passed, 0 skipped, 62 s, after all changes
- Demo: `python scripts/board.py` prints 7 rows (5 course, 2 research)
- Merged: wip/vm-setup into main by this session (Andrew, 2026-10-16), after pulling his c30c552 (Lab report 1 due Sun 18 Oct)
- Remaining: report the first heartbeat gap; then items 4-9 (new session)
- Bottlenecks: IT timeout policy (Andrew)

## 2026-10-17 (build account, session readme-check)
- Done: README setup steps 1-6 checked from a fresh clone of origin/main at efd8b22, no `private/`, new env `me295-readme` (inbox readme-check item 1, task c006)
- First attempt (2026-10-16) stopped by Andrew during step 2; restarted from the beginning; leftover partial env removed first
- df: 64 GB free of 100 GB before the env; env about 0.6 GB
- Step 1: Miniforge present, conda 26.7.2, base Python 3.14.7. Not reinstalled. README gap: `conda` not on the PATH of a plain PowerShell
- Step 2: `conda env create -f environment.yml -n me295-readme`: exit 0, 42 s. No solver warning. One conda-pypi notice after pip, harmless
- Step 3: installed Claude Code 2.1.302; `config/models.yaml` pins 2.1.293. Mismatch: the CLI updated itself. Not reinstalled
- Step 4: `python scripts/check_cli.py`: FAIL, "Claude Code 2.1.302 found; config pins 2.1.293", 0.2 s. No agent call made
- Step 5: `python -m pytest -q tests`: 198 passed, 5 skipped, 0 failed, 75 s. Skips: 5 in `tests/test_ops.py`, bash not on the PowerShell PATH. 1 RuntimeWarning (mean of empty slice) in `tests/test_record_tracker.py`
- Step 6: `sh` not on the PowerShell PATH; run with Git's `sh`. `install.sh`: "pre-push hook written", exit 0. Without `private/blocklist.txt`, `pre_push_check.py` exits 1 with "blocklist not found; push blocked". Every push is blocked; fails closed. No push from the clone
- README text fixed (251383d): conda on Windows, check and install the pinned Claude Code version, bash skips, Git Bash for step 6, blocklist format and effect. No code changes
- Fresh clone and `me295-readme` env removed; `me295` and `qb` untouched
- Re-pin (Andrew, 2026-10-17): Claude Code 2.1.293 -> 2.1.302 in `config/models.yaml`, pin check in `tests/test_auditor.py`, decision entry. Needed for the agent control feature (Agent View, `claude agents`) that runs the parallel build sessions; it requires the newer release. Earlier results stay recorded at 2.1.293
- Step 4 after re-pin (`me295` env, worktree): OK, Claude Code 2.1.302, login claude.ai (enterprise), model claude-opus-5-5, 2 turns, 5.0 s. One agent call
- Step 5 after re-pin: 198 passed, 5 skipped, 0 failed, 70 s
- Demo: `python scripts/check_cli.py` prints the version, login, model and `OK`
- Remaining: merge wip/readme-check; "README checked on 2026-10-17" in Lab report 1, noting the re-pin
- Bottlenecks: none

## 2026-10-23 (build account, session spec-audit)
- Done: spec `docs/specs/2026-10-23_spec-audit.md`, course half; branch `wip/spec-audit`; task c008
- Done: literature network location missing from the private paths file at start (stop item, reported in status 6915060); then added by spec-audit-r, which had copied the network to the VM; not copied again
- Done: six reviewer agent files `.claude/agents/audit-*.md`, one commit each (c7d3df3, f2f7d46, ab85c0b, fa7f248, 8a391f8, 52f32a7); `.claude/` is in the local git exclude, files added with `git add -f`
- Done: reviewers run as six parallel subagents, each writing one file in `docs/reviews/2026-10-23_spec-audit/`. Run times 7-20 min
- Results: specs 21 findings (1fa8f12), rules 11 (0176ce3), numbers 13 (c123706), kinematics 6 (c0e5136), bending-and-tracking 9 (5bcb744), evaluation 11 (f847be5)
- Results: 71 findings: 0 would change a reported number, 17 would change a design choice, 54 record only; 12 touch a frozen item. One STOP item (rules-1, the known 2026-10-12 hook hit in 304a3cb)
- Done: `SUMMARY.md` (2eb1215): findings ranked, spec item states (121 rows: 78 met, 7 partial, 6 not met, 11 not shown, 7 changed by decision), papers for Andrew to check
- Pre-push hook blocked one push: a literal account-at-domain placeholder in `specs.md`; reworded and amended before the push
- Tests re-run by the specs reviewer: 174 of 203, 173 passed, 1 failed (`tests/test_board.py::test_research_rows_never_in_tracked_files`, specs-3)
- No code, config, threshold, prompt or result changed. No server jobs, no tracker runs, no pipeline agent calls, no PDF opened
- Demo: `cat docs/reviews/2026-10-23_spec-audit/SUMMARY.md` prints the counts table, ranked findings and the paper list
- Remaining: spec-audit-check writes `CHECK.md`; Andrew marks findings; merge `wip/spec-audit`
- Bottlenecks: findings marks (Andrew); rules-4 and specs-20 on `origin/status/gate2` (Andrew)

## 2026-10-23 (build account, session spec-audit-check)
- Done: "spec-audit-check" section of `docs/specs/2026-10-23_spec-audit.md`; branch `wip/spec-audit-check` from `wip/spec-audit` (6b33b84); task c008, CHECK.md part
- Done: fresh check; read the reviewer files, SUMMARY.md and the cited sources only; no reviewer agent file, trace or transcript read
- Results: 17 of 17 design-choice findings confirmed; 10 of 10 record-only findings (seed 0) confirmed; 10 of 10 literature citations (seed 0) confirmed against the digests; 0 not reproduced; 0 wrong location
- Results: line offsets inside confirmed findings: rules-3 `PATH_RE` at `:52` (cited `:49`); rules-7 `:373` (cited `:374`); rules-10 one time in UTC
- Recomputed: width-free ratio on `width_change` -0.435 to -0.035 (1/400 px); growth-zone geometry at 2.105 and 0.84 um/px; all-decline replay 22 of 40 (held-out 12 of 15); pre-push scan `origin/main` 175 commits, 1 known hit
- No code, config, threshold, prompt or result changed. No server access, no tracker runs, no agent calls, no PDF opened. Reviewer files not edited
- Demo: `cat docs/reviews/2026-10-23_spec-audit/CHECK.md` prints the counts per reviewer and one row per checked item
- Remaining: Andrew marks findings in the reviewer files; coordinator merges `wip/spec-audit` and `wip/spec-audit-check`
- Bottlenecks: finding marks (Andrew)

## 2026-10-23 (build account, session host-setup)
- Done: workstation key login from the VM works; survey in `private/workstation.md`: 14 cores / 20 threads, 62 GB RAM, no usable GPU, 41-46 GB free disk, imaging drive not mounted
- Done: tracker environment built on the workstation from `envs/qb.yml` (micromamba, work folder, nice 19); tracker master d5f1829, gate2-windowed-coupling 52e9bd1 and stage-auxdata 888f972 copied there as git archives made on the VM
- Done: synthetic test, rod `v3_growth_zone_clean_s10`, state st1: render byte-identical, tracks max |d| 2.3e-13 px against the lab-server run (limit 1e-6); tracking loop 4.4 s against 6.2 s
- Failed, 15:20: first attempt at the real-window frame transfer refused by the session's permission check (both routes); Andrew approved workstation access at 18:20 (inbox item 5)
- Done: real-window test, root 0708_m12, 4-6 h: tracks max |d| 1.1e-12 px; checker closure 5.533 px/h and plane_sections 256.99 %/h on both; tracking loop 8.8 s against 12.3 s (`results/2026-10-23_host_setup/README.md`)
- Done: frames for the test: the root's montage folder without histograms (961 frames, 5.54 GB); a frame subset does not load (the tracker checks the frame count against the stage table). Work folder 9.9 GB of the 20 GB cap; 36 GB free
- Done: upload key from the workstation to the lab server works; test outputs and done marker in the task's lab-server folder (11 files)
- Done: optional `host:` field on the task board (`scripts/board.py`, `tasks/README.md`), set on every open course task; `tests/test_board.py` 10 passed; full suite 205 passed
- Done: decisions entries for host roles, the one-host-per-part rule, the reproduction and the whole-folder frame rule
- Demo: `python scripts/board.py` prints the board with a host column
- Remaining: coordinator merges and applies the host assignment (status file, item 3)
- Bottlenecks: workstation disk: room for about one more root montage under the 20 GB cap

## 2026-10-23 (build account, session freeze-v3)
- Done, item 1: status and task c011 started (first commit on `wip/freeze-v3`)
- Done, item 2: `docs/proposals/2026-10-23_freeze-v3.md`. Scoring set 48 rods on new seeds 20-22: accept_clean 15, accept_repaired 15, decline 18 (expected; labels from a tracker-only sweep). All-decline 18 of 48, balanced accuracy 1/3
- Proposal: metrics in `measure/metrics.py` (per-class accuracy, balanced accuracy, false-accept rate, coverage, abstention precision and recall); 3 repeats per rod for the LLM methods, unanimity rate and Fleiss kappa
- Proposal: v3 rods at 2.105 um/px, tip 96 px/h (2.4 px/frame, from the timing run on `wip/dispatcher`), growth zone s_mid 200 px, width 45 (peak REGR 54.0 %/h at 421 um, zone 543 um; computed from `measure.rod.richards_velocity`), tracked length 500 px, stage follows the tip every frame; bent rods 16, 20, 24 and 30 deg/h
- Proposal: kinematics-1, width-free ratio corrected for curvature (exact on field-level rods); not dropped. Claude Code 2.1.302 recorded in v3. New held-out injector `stage_log_missing`
- Proposal: about 490 tracker runs (over the 300 limit; asks a cap of 600), 288 LLM runs. No run made
- Approved by Andrew 13:41 with a fixed non-growing rod added (set of 51: accept_clean 18, accept_repaired 15, decline 18), cap 600 tracker runs; recorded in `docs/decisions.md` (d9d5318)
- Done (1a16f11): v3 cases in `measure/rod.py`, v3 frames in `measure/render.py`, `stage_log_missing` and v3 zone in `measure/render_heldout.py`, corrected `width_free_ratio` (field-level error under 1e-3 on 11 rods; v2 width_change max 0.435 -> 0.000), no-growth limit 0.5 %/h, `measure/metrics.py`; `tests/test_freeze_v3.py`
- Done (7eb7cc3): no rename or overwrite on the lab server (spec audit rules-2): `qb_track.py` writes once and marks `.ok`, `make_rod.py` refuses an existing rod, `sweep.py` counts only `.ok` outputs and leaves partial files, code folder per commit from `git archive`, plan and log names per start; per-rod track length
- Done (47a3c47, ece537c, 9eb747d): `scripts/synth/scored_v3.py`; v3 seeds in `config/scoring_seeds.yaml`; README steps. Suite 242 passed, 5 skipped
- Run: one smoke rod as single jobs, 44 s, checks pass, centre error 0.35 against 1.35 %/h
- Run (433fdcf): clean basis, 30 rods x seeds 10-14, 100 tracker runs in 2 sweeps, 0 failed, 405 s and 149 s wall, load at most 6.13 on 32 cores, work space 7.57 -> 9.47 GB. Largest clean values rigid_invariance 1.42, closure 0.36, plane_sections 2.97 %/h; flank error 0.575 %/h. Thresholds and tolerance stay. `results/2026-10-23_freeze_v3/basis.md`
- Andrew freed lab-server space (v2 renders removed, 4.9 GB). Lab-server limit of 2 jobs per account built into `RemoteRunner` (e454378)
- Run (f599564): held-out sizing at v3 geometry, seeds 10-12, 36 tracker runs, 0 failed; all six faults fail 3 of 3 at the v2 sizes; no size change
- Run (6ebc9db): labels of 51 rods, 228 tracker runs, 0 failed. `v3_bend30_clean_s20` fails closure 4.51 px/h with a good measurement: kept accept_clean (Andrew, option a). `displacement_exceeds_patch` 2x6 not repairable at v3 speed: decline. Classes 18 / 12 / 21
- Claude Code re-pinned to 2.1.310 (installed version); tag `freeze-v3` on e1e672a
- Run (869f130): method-phase tracker runs, 124 in 7 rounds, 0 failed (loop stopped once by Claude Code on VM memory; restarted in the foreground by Andrew). Script and remedy tree, 102 runs; second runs from the cache identical 102 of 102
- Run: 306 LLM runs (diagnostician and single agent, 3 repeats), 0 harness errors, CLI 2.1.310 throughout. Stopped twice on VM memory (157 of 306); resumed in 15 blocks of 8-13 runs, free-memory floor 1.5 GB (Andrew), free 1.7-2.4 GB before each block
- Tracker runs in all: 528 of the 600 cap, 0 failed
- Results (`results/2026-10-23_freeze_v3/README.md`): balanced accuracy remedy tree 0.81, diagnostician 0.69 (0.69-0.69), script 0.67, single agent 0.60 (0.57-0.64), all-accept 0.67, all-decline 0.33. False accepts per run set: script 18, remedy tree 4, diagnostician 0, single agent 0. Unanimity over 3 repeats: diagnostician 39 of 51 (Fleiss kappa 0.776), single agent 24 of 51 (0.503)
- Found: all 12 accept_repaired rods have a good unremedied measurement, so accepting without a remedy scores them correct (script 12 of 12). `stage_log_missing`: no LLM run and no remedy-tree run correct (0 of 9, 0 of 3). `second_root`: 0 correct for every method
- Also found: Edge crash dumps took 54.5 GB in the user profile on the VM (reported to Andrew, who cleared them)
- Demo: `python scripts/synth/scored_v3.py eval` prints the metrics tables from the committed runs
- Remaining: coordinator merge of `wip/freeze-v3`; Andrew reviews the results README
- Bottlenecks: none

## 2026-10-23 (build account, session autotrace)
- Done: task c013. Landmark rule from 9 July hand traces: drafts end 35 px (74 um) behind the root apex; July traces run tip to base
- Done: net drafts for all 140 tracing-pack frames on the workstation (tile mode, fine-tuned midline net): 140 drafted, 0 with no root; net 2338 s, conversion 81 s, previews 36 s
- Done: 140 previews (28 held out, labelled and skipped), index, held-out list and worklist, review tool and apply step in the pack's `review/` folder on the lab server; tested headless on 3 frames. Counts in `results/2026-10-23_autotrace/README.md`
- Demo: `python review_traces.py . --backend MacOSX` in the review folder shows frame 1 of 112 and saves each y/n to `review.csv`

## 2026-10-24 (build account, session autotrace)
- Done: Andrew's review checked (72 y, 40 n; 109 traced, 3 skipped; 28 held-out hand-traced)
- Done: training list of 181 compliant traces (72 July include-yes in-window + 109 pack; 43 July traces refused; no held-out frame or root), seed 20261023
- Failed: cluster P100 job with the original recipe ran out of GPU memory at the first step ($0.008); V100 job cancelled while pending (start estimate 10 days out, $0)
- Done: cluster P100 job with gradient accumulation (batch 3 x 2, Andrew's option A): net2_midline_ft2, 20 epochs, best validation loss 0.0022, 1 h 23 min, $0.234; spend today $0.691 of $5
- Done: held-out score (28 frames, 16 roots): base net2 off the root on 24; net2_midline_ft distance median 2.9 px, p90 7.4 px, end +28 px; net2_midline_ft2 distance median 2.4 px, p90 6.4 px, end +23 px; 0 no root and 0 off the root for both fine-tuned nets
- Demo: the score table in `results/2026-10-23_autotrace/README.md`
- Done: net2_midline_ft2 adopted by planning (2026-10-24 05:05); weights copied beside the dispatcher's tracker weights on lab server and workstation, new file name, md5 checked (item 14)
- Remaining: none for autotrace; the dispatcher reruns the 3-root slice with ft2
- Bottlenecks: none

## 2026-10-24 (build account, notes for spec audit specs-9 and specs-13)
- Spec closed: `2026-10-09_checker-and-synthetic-rods.md`, closed by the 2026-10-23 spec audit: 12 items met, 1 partial, 1 not met, 1 not shown, 2 changed by decision (`docs/reviews/2026-10-23_spec-audit/specs.md` section 1)
- Spec closed: `2026-10-10_bent-rods-width-change-rotation.md` and `2026-10-10_repair-criteria.md`, closed by the same audit: 9 met, 3 partial, 2 not shown (both specs together; specs-6, specs-7)
- Spec closed: `2026-10-11b_padding-flank-tolerance-coupling-weight.md`, closed by the same audit: 5 met, 1 partial, 1 not shown (specs-8)
- Spec closed: `2026-10-11c_world-coordinate-smoothing-uncoupled.md`, closed by the same audit: 4 met, 1 not shown
- Gap 2026-10-17 to 2026-10-23, no session entry on main at the time: task c004, Lab report 1 marks filled 2026-10-17 by Andrew with the planning account; task c007, literature network built outside the VM 2026-10-18 to 2026-10-23, kept out of this repo by decision (2170ca5); coordinator items 6-7 on 2026-10-23 (2170ca5, c730662)

## 2026-10-24 (build account, session audit-marks)
- Mistake: at start the session took itself for the coordinator and pushed coordinator items 15 and 17 to main: 915859a (merge wip/autotrace), 074e102 (board accepts a host note in parentheses; c014 and c015 had failed `test_board`), eaaa37b (`sweep.py` removes only the lock it wrote). Suite 253 passed. Andrew kept them; the coordinator records them
- Done: item 3, small fixes, one commit each: rules-3 069d5e8 (11 home-relative or server paths to role names; locations in `private/paths.md`), rules-5 3378952 (14 access-method wordings), numbers-3 to -9 af951e1 (corrections section in Lab report 1; log, summary, background wording), kinematics-3 and -5 0469497, specs-11 ed8279a, specs-9 and -13 3163fec (notes above)
- Done: item 1, all 71 course audit findings marked: 13 handled (freeze v3 / v3.1), 17 fixed, 2 known limit (report), 39 no action; marks line in SUMMARY.md
- Done: item 4, research audit: MARKS_2026-10-24.md (58 ids) and PLAN_AMENDMENTS_2026-10-24.md written as new files in the research audit folder on the lab server, md5 checked; tracker repo docs commits on `offshoot-structure-tensor`, 919c740 (kinematics-3) and 7f69563 (tracking-8), pushed
- Blocked: item 2, `git push origin --delete status/gate2` refused by the session's permission check; decisions entry written; Andrew runs the delete
- Demo: `cat docs/reviews/2026-10-23_spec-audit/*.md | grep -c -- "- Andrew: accepted"` prints 71
- Remaining: Andrew deletes `status/gate2`; coordinator merges wip/audit-marks
- Bottlenecks: the remote branch delete, on Andrew

## 2026-10-24 (build account, session freeze-v31)
- Done: `scripts/synth/scored_v31.py`, freeze v3.1 driver on top of `scored_v3.py` (v3 code unchanged); `tests/test_freeze_v31.py` 3 passed (1c1a548)
- Done: second_root cause from the v3 runs: only plane_sections fails; crop_or_mask leaves every value unchanged; `use_width_free_ratio` makes all applied checks pass with a good centre, so methods accept. Alternative repair: remedy tree 3 of 3, diagnostician 9 of 9, single agent 6 of 9 (`results/2026-10-24_freeze_v3.1/second_root.md`)
- Done: sizing sweep 1 on the lab server: stopped by the 10 GB work-space limit after 13 of 114 runs, 0 failed. Lab server then set to storage only (Andrew); tracker runs moved to the workstation
- Done: runner settings `rods_dir`, `max_gb` (95764c7); cache-match test on the workstation passed: renders identical 44 of 44 files, tracks within 3.4e-13 px (`cache_match.md`, ec9c589)
- Done: sizing sweeps 2-3 on the workstation: 108 runs, 0 failed. 121 tracker runs logged in all, 120 distinct outputs (cap 300)
- Done: sizing (`sizing.md`): no fault qualifies on 3 of 3 seeds; register_frames repairs bad_stage_correction at 5 px on 1 of 3. Spec stop rule met (fewer than 3 faults). Andrew chose option a: v3.1 ends, v3 stays the scored set; no tag, no labels, no method runs
- Done: outputs on the lab server, 464 files, count and sha256 verified; then 3,660 workstation render files of the 78 sweep rods deleted (1.74 GB) under Andrew's one exception, each logged; log stored on the lab server
- Done: `results/2026-10-24_freeze_v3.1/README.md`; README section; decisions entry (size steps, cache-match test, runner settings); full suite 256 passed
- Demo: `python scripts/synth/scored_v31.py sizing` prints the sizing table
- Remaining: none for c014. Coordinator merges wip/freeze-v31
- Bottlenecks: none

## 2026-10-24 (build account, session coord-tick)
- Done: `scripts/ops/coordinator_tick.ps1` (lock, fetch, sorted ls-remote hash, skip under 60 min, headless `claude -p` pass stopped at 20 min, log lines start/commit/exit/end/pings) and `scripts/ops/install_coordinator_tick.ps1` (task `me295-coordinator-tick`, 10 min, S4U, IgnoreNew); 2adff36
- Done: 3 tick tests in `tests/test_ops.py` with stubbed git and claude (skip on unchanged refs, order-independent hash, hourly full pass, live lock); `tests/test_ops.py` 8 passed
- Done: docs: `CLAUDE.md` Agents, `docs/agents/README.md`, `docs/decisions.md`, coordinator inbox item 20 (19 on its branch; renumbered at merge), `README.md`
- Done: hand test (Andrew, main repo folder): full pass 168 s, exit 0, 15 turns, out 5816 tokens, cache read 625818, 0.56 USD; merged wip/freeze-v31 (2c373d1, suite 256 passed), status 6608cca. Skip tick 13:08: no Claude call
- Demo: `powershell -File scripts/ops/coordinator_tick.ps1` appends to `OPS_DIR/coordinator_tick/tick.log` (skip line, or start/commit/exit/end/pings)
- Remaining: Andrew installs the task elevated; check the first scheduled (S4U) full pass in the log; stop live coordinator sessions
- Bottlenecks: install on Andrew (elevated shell)

## 2026-10-23 (build account, session dispatcher)
- Done, B1 (23443d2): `docs/proposals/2026-10-23_dispatcher.md`. Typed actions split_root, estimate_cost, request_approval, submit, wait, collect, retry, finish; orchestrator enforces budget and shared-machine limits; fixed-script baseline; fake-queue tests. No dispatcher code until Andrew approves
- Done, B2 (9bfb316): one real window timed on the lab server, root 0708_m12 (drought, mannitol), 80 frames per 2 h window, uncoupled, one single-thread job at lowest priority. Midline 31-33 CPU s, 0.25 GB; tracker 26-50 s wall (tracking loop 12-13 s), 3.95 GB peak; output 0.92 MB per window. Load (1 min) at most 1.45 of 32 cores
- New: `qb_track.py --from-h --to-h` (window only); `scripts/remote/real_midline.py` (provisional midline); `scripts/remote/time_window.sh` (load check, nice, ionice, `/usr/bin/time -v`)
- Checker on the timing root failed, t2 (2-4 h) and t3 (4-6 h): closure 68.2 and 76.5 px/h (threshold 1.0), plane_sections 358 and 254 %/h (threshold 3.25). Cause: stage-tracking moves are in the movie's auxiliary data table, not in the stage-position table the tracker reads, so stage correction is zero. Not in the fault list. Stopped for Andrew
- Done, B4: `results/2026-10-23_tracker_timing/` (README, timing.json, estimate.py, estimate.md). 1.04 core-s per frame. All 102 include-yes roots once at 3 settings per window: 153 core-hours, about 38 h at 4 lab-server workers, $1.84 on the cluster. Worst case 118 roots x 24 h x 10 settings: 652 core-hours, $7.83
- B3 cluster trials: connection up, work folder made, no job submitted, $0.00 spent. The first data copy to the cluster was refused by the session permission check; not retried
- Tests: 202 passed, 1 failed (`tests/test_board.py::test_research_rows_never_in_tracked_files`: a research task file outside the repo has state 'waiting on Andrew', not in the board's state list; not this session's file), 130 s
- Demo: `python results/2026-10-23_tracker_timing/estimate.py` prints the cost table
- Remaining: Andrew approves or changes the proposal; stage-correction source for real movies; cluster copy permission; then B5 (dispatcher, real slice)
- Bottlenecks: proposal approval, stage-tracking table, cluster copy permission (Andrew)

## 2026-10-23 (build account, session dispatcher, inbox item 6)
- Done: cluster copy of 0708_m12 checked against the lab-server copy: 1931 files, same names and sizes, 5,599,241,881 bytes
- Done: two runner configs (CPU, P100) and a ledger check script written, both outside the repo. Spent today $0.23 (earlier runner test). P100 nodes free at check time
- Found: the cluster runner, like the lab tracker, reads no stage-tracking table; montage movies get zero stage correction
- Done: probe on the lab server, t3 re-tracked with cumulative stage-tracking moves: closure 76.5 -> 5.5 px/h (sign +), 158.6 px/h (sign -); plane_sections 254 -> 256 %/h, unchanged. `results/2026-10-23_tracker_timing/README.md`
- Decision (Andrew): stage correction goes into the tracker repo loader, then the runner install; no dispatching before that. Cluster jobs not submitted
- Demo: `python results/2026-10-23_tracker_timing/estimate.py` prints the cost table
- Remaining: stage correction in the tracker repo and runner (Andrew or research lane); then the two cluster jobs; closure residual 5.5 px/h and plane_sections on real movies; proposal approval
- Bottlenecks: tracker-repo stage correction (Andrew); proposal approval (Andrew)

## 2026-10-23 (build account, session dispatcher, inbox item 7)
- Done: tracker repo branch `stage-auxdata` 888f972: stage-tracking table reader, summed positions for constant stage tables, `stage_source`, raw two-tile folders raise; tracker tests 46 passed, 9 skipped
- Done: validation on 0708_m12 t2, t3 (lab server): background drift 80-85 -> 1-3 px/h with sign +, step after frame; pass. Course checker closure t3 76.5 -> 5.53, t2 68.2 -> 11.2 px/h (fail; tracked length inside growth zone); plane_sections unchanged
- Done: scan of 122 montage folders: 121 counts match; 0727_cc7 155 steps for 857 frames, flagged
- Done: private runner copy on the cluster with 888f972; root listing works
- Failed: cluster job script not written; permission check refused it. No job submitted; no compute node used
- Remaining: permission or Andrew to write and submit the 2 cluster jobs; 0727_cc7 decision; proposal approval
- Bottlenecks: cluster submit permission (Andrew); 0727_cc7 (Andrew)

## 2026-10-23 (build account, session dispatcher, inbox item 8)
- Done (696784d): `0727_cc7` usable_to_h 9.5 -> 4.05 (stage-tracking table ends at frame 154, 4.059 h); rule in decisions and manifest README
- Done: closure vs tracked length, lab server, t2 and t3 at 700 and 950 px: t3 0.65 (pass at 700) and 4.71; t2 7.22 and 5.08 px/h. Not monotonic; checker unchanged
- Done: plane_sections 440-558 %/h; cause: curvature noise of the provisional pixel-skeleton midline (0.04-0.09 /px per frame at smoothing 0)
- Done: cluster GPU job 5350185 (P100): ok, 80 frames, 11 min 15 s, $0.032, stage_source aux_stage_tracking. Previews fail: midline ends about 280 px short of the tip. Stopped for Andrew. CPU job 5350184 still running at 31 min
- Done (697321b, c42dfca, and the next commit): B5 part 1: `agents/dispatcher.py` (engine, typed actions, fake queue, script baseline), `agents/prompts/dispatcher.md`, `config/dispatcher.yaml`, `scripts/demo_dispatcher.py`; `tests/test_dispatcher.py` 19 passed; full suite 222 passed, 0 failed, 64 s
- Done: tracker `stage-auxdata` merged into `gate2-windowed-coupling` with --no-ff, 52e9bd1, pushed; tracker tests 46 passed, 9 skipped
- Demo: `python scripts/demo_dispatcher.py` prints 1189 windows collected, 51.1 core-hours, 20 retries, 20 succeeded, peak 4 workers, 15.5 h fake wall time
- Remaining: CPU job result and ledger; net midline at SlideBook scale (Andrew); closure residual cause; plane sections with a smooth midline; B5 part 2 (real slice)
- Bottlenecks: runner net scale on SlideBook frames (Andrew); closure and plane sections not understood yet

## 2026-10-23 (build account, session dispatcher, inbox items 9-10)
- Done: cluster CPU job 5350184: TIMEOUT at 2 h 0 min 20 s; midline stage 6805 s (85 s per frame on 8 cpus); $0.193. Ledger actuals written; spent today $0.45 actual
- Done: net-scale sweep, lab server CPU, 5 frames, factors 1.0, 1.5, 2.0, 2.506: midline end to tip median 617, 543, 282, 299 px; tip net within 19-30 px at all factors. No factor reaches the tip; cause seen in the preview: tip zone clipped black by the contrast stretch. No GPU rerun. Stopped for Andrew
- Done: closure worst pairs (t3 pair 7, t2 pair 16): whole-pixel jumps of the provisional midline tip (0-6 px per pair) against a smooth tracked tip (about 2 px per pair); not stage, not tracking
- Item 10 noted: at most 2 lab-server jobs of this account; this session's job scripts start only when no other job of this account runs
- Remaining: Andrew: contrast setting for the net midline, or another midline source; then GPU rerun, closure and plane sections with the net midline; B5 part 2
- Bottlenecks: net midline does not reach the tip (Andrew)

## 2026-10-23 (build account, session dispatcher, inbox items 11-15)
- Item 11 replaced by item 14 before it ran (lab-server load 26 of 32 from another user; no job started)
- Done, item 14: tracker tile mode, fine-tuned net2, workstation, 5 frames of 0708_m12 t3: midline end to tip median 2.0, 2.2, 3.2 px at low percentile 1, 0.3, 0.1 %; tip confidence 0.67, 0.75, 0.76. Kept 0.1 % (decisions)
- Done: net midline on the whole t3 window: 80 frames, 1411 s on 8 threads; tracked at 400, 700, 950 px: closure 0.95 (pass), 1.48, 2.26 px/h; plane_sections 134, 216, 247 %/h (fail). Cause of plane_sections: midline curvature noise (0.01-0.04 /px per frame at smoothing 0)
- Done, item 14: tracing pack, 140 frames, 84 roots, 769 MB, 16 held-out roots; worklist in trace_midlines.py state format
- Items 12, 13, 15 noted: workstation ssh form, disk rule (36 GB free before and after every step; work folder 9.9 GB), host assignment
- Demo: `python scripts/demo_dispatcher.py` (unchanged)
- Remaining: Andrew: plane-sections curvature source (freeze item); traces; then B5 part 2 (real slice)
- Bottlenecks: plane sections on real movies (Andrew)

## 2026-10-23 (build account, session dispatcher, inbox item 16)
- Done: proposal `docs/proposals/2026-10-23_real-midline-smoothing.md` (recommend spline fit per frame, residual = pixel quantization; v3 synthetic validation within 1e-3). Not implemented
- Done: B5 part 2 code: `measure/real_runner.py`, `scripts/real_slice.py`, `tests/test_real_slice.py` 6 passed; full suite 228 passed, 66 s
- Done: `python scripts/real_slice.py --no-agent` on 0708_m12 4-6 h: dispatcher script finished in 1 round; closure 0.945 px/h pass; plane_sections 134 %/h fail; rigid invariance not run. `results/2026-10-23_real_slice_noagent/`
- Blocked: agent run; Claude Code 2.1.310 installed, 2.1.302 pinned on main; re-pin on wip/freeze-v3
- Demo: `python scripts/real_slice.py --no-agent` prints the dispatcher summary and the check values
- Remaining: agent run after the re-pin; smoothing decision (Andrew)
- Bottlenecks: Claude Code pin (freeze-v3, Andrew); smoothing proposal (Andrew)

## 2026-10-23 (build account, session dispatcher, inbox item 17)
- Done (b972c29): `measure/midline_fit.py` (spline fit, residual 0.289 px rms), `tests/test_midline_fit.py` 4 passed, `scripts/synth/validate_midline_fit.py`
- Failed: v3 synthetic validation of the fit: 164 of 241 runs within 1e-3; every bending, width-change and midline-jitter rod changed; max change closure 1.14 px/h, plane_sections 10.7 %/h; 3 pass/fail flips. Not adopted, rule not retuned. Real t3 for information: plane_sections 134 -> 36 %/h with the fit
- Done: main merged (re-pin 2.1.310); suite 234 passed
- Done: real slice with agents, 0708_m12 4-6 h (provisional net): dispatcher agent 2 rounds; closure 0.945 pass, plane_sections 133.6 fail; diagnostician smooth_midline light then decline (midline_jitter); auditor report (0 accepted). `results/2026-10-23_real_slice/`
- Fixed: auditor call with no accepted run (empty id list was not a valid schema); slice script gives request_info and report only; `--audit-only`
- Demo: `python scripts/real_slice.py` runs the chain and prints each stage's result
- Remaining: plane sections on real movies (Andrew: after option 1 failed); fine-tuning after traces
- Bottlenecks: plane-sections approach (Andrew)

## 2026-10-24 (build account, session dispatcher, inbox item 18)
- Done: real-movie checker profile (`agents/executors.py` CHECK_PROFILES; plane sections reported, not gating on real windows); baselines' `failing` skips non-gating checks; `audit/view.py` marks non-gating checks only when present; `tests/test_check_profiles.py` 6 passed
- Done: rigidly moved copy of a real window (`scripts/remote/real_moved.py`, `RealRunner.ensure_moved`); warp checked against the point transform (0.3 px)
- Done: real slice with agents, 0708_m12 4-6 h (provisional net): rigid_invariance 8.83 %/h FAIL (2.0), closure 0.945 pass, plane_sections 133.6 reported; diagnostician smooth_midline light rolled back (rigid 16.76), decline; auditor report. `results/2026-10-24_real_slice/`
- Found: rigid-invariance difference on the real window 0.8-3.4 %/h in the centre profile interior, 8.8 at the chain end, flanks up to 4-6 %/h
- Tests: 240 passed, 1 skipped (cv2 test, tracker env only; checked there), 73 s
- Demo: `python scripts/real_slice.py` runs the chain and prints each stage
- Remaining: Andrew: rigid invariance on real windows above its synthetic threshold
- Bottlenecks: rigid-invariance reading on real movies (Andrew)

## 2026-10-24 (build account, session dispatcher, inbox item 19)
- Done: whole-pixel moved copy of a real window (`scripts/remote/real_moved.py --mode whole_pixel`, cropped reference + shifted twin; exact in a test); `RealRunner` default whole_pixel
- Failed, step 1: rigid_invariance 7.29 %/h (threshold 2.0) on 0708_m12 4-6 h; first 250 px agree within 1.0 %/h, difference grows toward the chain end (5.8 %/h centre at 350-400 px, 7.3 minus flank at 400-450 px). `results/2026-10-24_rigid_whole_pixel/`
- Done: profile-window rule fixed in decisions before the rerun (s up to the last centre point tracked in every frame, both copies); `agents/executors.py` real_rigid_invariance; tests; suite 242 passed, 1 skipped
- Failed, step 2: rigid_invariance 5.76 %/h at s = 375 px (window s <= 398 px). `results/2026-10-24_rigid_window/`
- Stopped for Andrew (step 3): no threshold change
- Demo: `python scripts/real_slice.py --no-agent` prints the check values
- Remaining: Andrew's decision on rigid invariance for real windows
- Bottlenecks: rigid invariance on real windows (Andrew)

## 2026-10-24 (build account, session dispatcher, inbox item 20)
- Done, step A: controls (zero shift 0.000 %/h; padded uncropped 7.286 %/h, equal to cropped); basal points 520-575 px from frame edges (margin 54 px), no frozen points, valid frame pairs equal in both copies. `scripts/rigid_cause_test.py`, `results/2026-10-24_rigid_cause_test/`
- Done, step B (second branch): real-movie profile gates closure only; rigid invariance reported with full-range and profile-window values; decisions entry (planning account under delegation); `agents/executors.py`, tests updated; suite 242 passed, 1 skipped
- Done: real slice with agents: closure 0.945 pass; rigid 7.29 (window 5.76) and plane sections 133.6 reported; diagnostician not called (no gating failure); auditor flagged the accepted run from the non-gating values. `results/2026-10-24_real_slice_closure_gate/`
- Demo: `python scripts/real_slice.py` runs the chain and prints each stage
- Remaining: new midline net (autotrace) before any non-provisional real result
- Bottlenecks: none for this item

## 2026-10-24 (build account, session dispatcher, inbox items 22-27)
- Done: runner takes midline weights and tag from config (ft2); tag in every net-midline, copy-midline, track and cache name; VM memory wait (1.5 GB) before host steps (089a340)
- Done: whole-pixel rigid copies shared across nets, only midline files tagged (ce70876); `--config` takes several runner configs, each window on the host whose config lists it (c0284e1); suite 249 passed, 1 skipped
- Done: ft2 net midlines, 4-6 h: 0708_m12 2939 s and 0711_c1 3452 s (lab server, started before item 25), 0721_m10 1663 s (workstation); tip confidence medians 0.572, 0.176, 0.249
- Done: 0721_m10 montage copied to the workstation (832 frames); work folder 18.0 GiB of 20, 27 GB free
- Done: 3-root agent run, wall 1459 s: closure 4.52, 64.2, 4.66 px/h (threshold 1.0), all FAIL; diagnostician declined all 3 (bad_stage_correction; 2 registration remedies rolled back); auditor 0 accepted. `results/2026-10-24_real_slice_3roots/`
- Done: 0708_m12 4-6 h closure 0.945 with ft, 4.52 with ft2 (same tracker, settings, window)
- Demo: the README 3-root command prints check values, diagnostician outcomes and the auditor report per window
- Remaining: Andrew's or planning's call on the ft2 closure regression and on 0711_c1
- Bottlenecks: closure fails on every ft2 window (Andrew, planning)

## 2026-10-24 (build account, session dispatcher, inbox item 28)
- Done: closure cause, 0708_m12 4-6 h, ft vs ft2 (`scripts/closure_tip_compare.py`, `results/2026-10-24_closure_ft_vs_ft2/`): tip jump median 2.00 px both, p90 4.58 / 4.30; closure 0.945 / 4.52; with the tip fitted in time 2.96-3.75 / 4.36-5.15 px/h. Jitter does not explain the change; tip stabilization not applied; stopped
- Done: control-root candidates, ft2 tip confidence on 5 frames (rule >= 0.5): 0714_c10 0.310, 0714_c11 0.026, 0711_c2 0.418. None passed; no full run; stopped
- Done: decisions entries for Andrew's two choices with these outcomes
- Demo: the `closure_tip_compare.py` command in the results README prints the table values as JSON
- Remaining: Andrew's call on closure on real windows (neither net closes with a smoothed tip) and on the control root
- Bottlenecks: real slice blocked on both (Andrew)

## 2026-10-24 (build account, session dispatcher, inbox items 29-30)
- Done: decisions: real-movie closure known limit; control-root rule (ft2 net tip within 15 px of the mask apex, median of 5 frames) replaces the confidence bar; "midline end" read as the net tip point, confirmed by planning
- Done: `scripts/remote/tip_apex_probe.py`: net tip to apex 0711_c2 4.5, 0714_c10 4.1, 0708_m12 6.4, 0721_m10 9.2 px; tracking-polyline end 27-43 px on every root (by design)
- Done: 0711_c2 4-6 h ft2 net midline on the workstation from its 80 window frames, 1829 s; work folder 19.27 GiB of 20
- Done: 3-root agent run (0708_m12, 0711_c2, 0721_m10), wall 597 s: closure 4.52, 20.4, 4.66 px/h, all FAIL; rigid 7.13, 3.51, 7.26; diagnostician declined all 3 (bad_stage_correction, remedies rolled back); auditor 0 accepted, no condition conclusion. `results/2026-10-24_real_slice_3roots_c2/`
- Demo: the README command in that results folder prints check values, diagnostician outcomes and the auditor report
- Remaining: merge wip/dispatcher (ready); real-movie closure root cause is a research-lane item after 28 Oct
- Bottlenecks: none for the course slice

## 2026-10-24 (build account, session diag-analysis)
- Done: task c020, spec 2026-10-24b section D. From the freeze v3 traces only; 0 tracker runs, 0 LLM calls
- Done: `docs/proposals/2026-10-25_diagnostician-repair-misses.md`; read-only table `scripts/synth/repair_misses.py`
- Found: accept_repaired, diagnostician 16 of 36 correct, 20 misses, all decline, 0 at the step limit. Remedy tree 9 of 12
- Found: group A, 11 runs (rigid_drift 6, bad_stage_correction 5): declined with no remedy tried, 10 at step 2 after `stage_log_summary` only. Stated reason: no listed remedy fixes a stage-correction error. `register_frames` repairs all 6 rods in the label sweep; the 7 correct runs applied it on identical evidence
- Found: at v3 geometry the stage moves on 40 of 40 pairs, so the at-moves / elsewhere split of `stage_log_summary` carries no information. rigid_drift named bad_stage_correction in 9 of 9 runs
- Found: group B, 9 runs (stage_log_missing): `register_frames` applied 9 of 9, then rolled back, because closure after registration is not computable and `no_progress` counts that as unresolved. The label rule (`checks_pass`) drops it and labels the rod repairable. Remedy tree fails the same way (0 of 3)
- Proposal: C1 prompt fault-to-remedy map; C2 per-pair spread in `stage_log_summary`; C3 roll-back and label rules to agree (Andrew, option a or b). None applied
- Note for the planning account: `docs/proposals/2026-10-25_not-computable-check-rule.md` (C3, to resolve with Andrew)
- Demo: `python scripts/synth/repair_misses.py` prints one line per run and the counts per fault and group
- Remaining: Andrew decides C1-C3 for a later freeze (not v3.1: prompts unchanged there)
- Bottlenecks: none

## 2026-10-24 (build account, session closure-fix, task c017)
- Done: spec 2026-10-24b A. Tests (1)-(4) on the cached ft2 tracks of 0708_m12, 0711_c2, 0721_m10 (4-6 h): no definition closes at 400 px (2.73-20.43 px/h); `scripts/closure_definitions.py`, `results/2026-10-25_closure_definition/definitions.json`
- Done: cause found at the chain base, not at the tip: the 400 px base lies in the growth zone (world speed about 0 only past s = 550-650 px); base moved 5.4, 38.8, 11.1 px over 2 h. The chain starts at the midline end (gap 0 px), not 35 px behind it
- Done: chain-base test on the lab server, 9 tracker runs (400, 700, 1000 px; one at a time, single thread, nice 19, own task folder c017): closure at 1000 px 2.36, 3.17, 2.19 px/h; `scripts/closure_base_test.py`, `base_test.json`
- Done: stage checks: steps whole multiples of 2.105 um; sign + and lag 0 best on 0708_m12 and 0721_m10
- Done: fix: definition (1) kept, real windows tracked to 1000 px (`measure/real_runner.py`); decisions entry; v3 validation 153 values unchanged (largest change 0.0, `scripts/closure_v3_validate.py`); pytest 303 passed, 1 skipped
- Demo: `python scripts/closure_v3_validate.py --tracks staging/tracks_freeze_v3` prints max_diff 0.0 and pass_changed 0
- Remaining: B computes real thresholds with 1000 px tracks; C reruns its windows at 1000 px (new cache names, L1000); rigid invariance at 1000 px not yet tested
- Bottlenecks: none

## 2026-10-24 (build account, real-calib session)
- Done: spec 2026-10-24b B. Calibration set and threshold rule committed before any compute (fce35c7, 0eb0839, 2aa1b9b; `docs/proposals/2026-10-24_real-calibration.md`): 16 control windows, 8 roots, 4 experiments, 7-9 h and 15-17 h; no overlap with the section C subset (agreed with the dispatcher session); fixed non-growing roots not used (other rig, about 0.84 um/px)
- Done: cluster work folder cap raised from 30 to 40 GB (Andrew; 51ff21f). ft2 midlines built by the section C chain on the cluster GPU (2 jobs on its ledger; spend since 2026-10-23 $0.92 of $15 after the first)
- Done: main merged (section A, 1000 px real tracks; 68ed54e); calibration at 1000 px with base diagnostics and short-midline flag (2c84074)
- Done: `scripts/real_calib.py` run on the lab server (single thread, nice 19, host checks): 18 windows from 9 roots; 12 measured; 5 screened out (tip 15.8-1189 px from the apex); 1 probe error; replacement root 0714_c13 added by the rule
- Done: real closure threshold by the rule: 18 px/h (p95 17.35, median 3.50, max 28.9, p95 without the largest 6.73). Rigid invariance reported only (inbox item 4): 6.52-97.8 %/h, median 35.8, p95 91.81. Plane sections no threshold (p95 363). Decisions entry; `results/2026-10-25_real_calibration/`
- Done: `python -m pytest -q tests`: 305 passed, 1 skipped
- Failed: first-pass host log overwritten by the second pass (script fixed to append)
- Demo: `python scripts/real_calib.py summary` prints the per-window table and the p95 rows (closure threshold 18)
- Remaining: section C applies the 18 px/h closure threshold in its real-movie profile
- Bottlenecks: none

## 2026-10-24 (build account, real-calib session, continued)
- Done: inbox item 5 (Andrew, option b): calibration extended; pool, windows (7-9, 11-13, 15-17 h), polyline-end tip rule (50 px) and fallback roots appended to `docs/proposals/2026-10-24_real-calibration.md` before computing
- Done: 48 ft2 midlines in total through the section C chain on the cluster GPU (4 jobs on its ledger; spend since 2026-10-23 $1.03 of $15); cluster folder cleared by the planning account under Andrew's one-time approval (inbox item 6)
- Done: `python scripts/real_calib.py run --ext --fallback` on the lab server (single thread, nice 19): 36 extension windows, 29 measured; with the first 12, 41 measured from 16 roots, 4 experiments. Fallback roots 0708_c10, 0708_c11 added by the rule (planned set reached at most 38)
- Done: real closure threshold 19 px/h (p95 18.87, median 3.60, max 28.9, p95 without the largest 17.47); 18 px/h marked superseded in decisions. Rigid invariance (median 27.5, max 201 %/h) and plane sections reported only. `results/2026-10-25_real_calibration/`
- Done: `measure/real_runner.py` job count counts python processes only (a bash-wrapped midline build counted as 3 and blocked every RealRunner); `nproc --all`
- Failed: 0714_c11 w7-9 and w11-13 measurement errors (`ValueError: arange: cannot compute length`, not traced); 0714_c4 failed the screen on all 3 windows
- Done: `python -m pytest -q tests`: 306 passed, 1 skipped
- Demo: `python scripts/real_calib.py summary` prints the 48-window table and the p95 rows (closure threshold 19)
- Remaining: section C applies 19 px/h in its real-movie profile and runs its checks and agents
- Bottlenecks: none

## 2026-10-24 to 2026-10-25 (build account, dispatcher session, task c019)
- Done: subset proposal `docs/proposals/2026-10-24_real-subset.md` (ea853da): 16 roots, 5 control, 5 drought, 6 recovery, all 5 experiments; windows 4-6, 11-13, 17-19 h; disjoint from the B calibration set
- Done: ft2 net midlines on the cluster GPU (P100) for 48 subset windows, 7 backup windows and 48 calibration windows for real-calib: 9 jobs, 60-100 s per 80-frame window; actual spend since 2026-10-23 $1.03 of $15; seg midlines on the lab server, about 30 s per window
- Done: tip rule v1 (net tip point within 15 px): 12 of 18 probed roots pass, all 6 fails drought or recovery. Rule v2 (item 33, polyline end within 50 px): 16 of 18 pass; subset refilled to 16 roots
- Done: all 48 windows tracked at 1000 px with moved copies (`scripts/real_track.py`), 80-117 s per window, lab server, single thread, nice 19
- Done: `config/checker_thresholds_real.yaml` (closure 19 px/h from section B) used by the slice for movie = real; synthetic thresholds unchanged
- Done: subset run 1 (`results/2026-10-25_real_subset/`), wall 1059 s: 43 accepted, 5 declined at closure; control 14/15, drought 12/15, recovery 17/18; auditor 2 flagged, 41 cleared; no base flag (frame-0 midlines 1072 px or longer)
- Done: repeat runs 2 and 3 (cached tracks only), wall 282 s and 249 s: outcome and auditor decision unanimous on all 48 windows (Fleiss kappa 1.0); fault named unanimous on 3 of 5 declined windows (kappa 0.4)
- Fixed: `real_slice.py` gave one dispatcher row per root (16 of 48 windows split); now one per window. Runner fetches an existing lab-server track instead of failing on the tracker's no-overwrite (0708_m8 17-19 h register remedy could not run in run 1). `tip_apex_probe.py` IndexError on short seg midlines. Suite 310 passed, 1 skipped
- Failed (my error): the first tracking run built one net midline on the lab-server CPU (0721_m10 4-6 h, 58 min); kill blocked; `real_track.py` now skips windows without a host midline
- Failed: two agent runs stopped for low VM memory (Claude Code reaper); the run now waits per window below 2 GB and repeats wait for 3 GB (item 38)
- Demo: `python scripts/real_subset_agreement.py results/2026-10-25_real_subset results/2026-10-25_real_subset/run2 results/2026-10-25_real_subset/run3` prints the agreement table (48/48 unanimous)
- Remaining: merge; 0727_mm6 profiles need a manual look before use (values kept off the public repo)
- Bottlenecks: none

## 2026-10-25, closure-fix item 3 (planning account)
- Done: `real_moved.py` write once with `.started` and `.ok` markers; runner reuse check updated; 2 tests; suite 310 passed, 3 skipped
- Why: no rename on the lab server (`CLAUDE.md`, rules-2)

## 2026-10-25 (build account, dispatcher session, task c022)
- Done: agent run over real-calib's first batch (dispatcher inbox item 39): 126 windows, 11 roots; run 4 reported, wall 1892 s: 114 accepted, 9 declined (all at closure; bad stage correction 8, midline jitter 1), 3 not collected (tracker 'arange' error, same 3 as real-calib); auditor 91 cleared, 23 flagged. `results/2026-10-25_full_batch_1_agents/`
- Done: runs 1-3 failed, each on a run-code fault, fixed and tested: collect error fails one window not the batch (`agents/dispatcher.py`); ssh keepalive and fetch of a finished host track (`measure/real_runner.py`); summary.json written before printing, console escapes (`scripts/real_slice.py`). Decisions 2026-10-25
- Done: `scripts/real_slice.py --moved-span`; `scripts/full_batch_agents_report.py` (public tables, auditor text reduced to agent behaviour, numbers masked); tests; suite 317 passed, 1 skipped
- Found: 4 windows with no computable closure were accepted with no check gating; the auditor flagged all 4
- Demo: `python scripts/full_batch_agents_report.py --run staging/c022/run4 --out results/2026-10-25_full_batch_1_agents` prints "123 windows" and writes windows.csv and tables.md
- Remaining: Andrew to decide whether a window with no computable gating check should be declined instead of accepted; whether REGR and flank values already on main in `results/2026-10-25_real_subset/` (tables.md, README) stay
- Bottlenecks: none

## 2026-10-26 (build account, session diag-analysis, freeze v4)
- Done: C1, C2, C3 (a) behind `candidate` in `config/models.yaml` (null = off), `agents/candidate.py`, `agents/prompts/*_v4.md`, `measure/info.py` `stage_log_spread`, `measure/score.py` `checks_pass` (6a19514, branch `wip/v4-candidate`)
- Done: switch check from the v3 cache, `scripts/synth/v4_replay_check.py`: off, 51/51 labels, 102/102 rule runs, 306 LLM traces (1319 steps) equal v3; on, only the 3 stage_log_missing labels change (to decline). Tests 315 passed, 1 skipped
- Done: labels of unseen seeds 26-28, `scripts/synth/scored_v4.py labels` (6b72d6a): 51 rods, accept_clean 18, accept_repaired 9, decline 24; 228 tracker runs on the lab server, 0 failed
- Done: development check, not a score (d75717b): diagnostician, v3 seed 20, 17 runs, 14 correct
- Done: proposal `docs/proposals/2026-10-25_freeze-v4-candidate.md` (b86abef); tag `freeze-v4` (e9f19f2)
- Done: scored v4 run, `results/2026-10-25_freeze_v4/` (bdc1f94): balanced accuracy script 0.67, remedy tree 0.93, diagnostician 0.93 (0.92-0.94), single agent 0.63 (0.58-0.69), all-decline 0.33. False accepts per repeat: script 18, remedy tree 2, diagnostician 0, single agent 0.3. Fleiss kappa diagnostician 0.887, single agent 0.626
- Done: tracker runs 404 of 420 (labels 228, method states 118, single jobs 58), 0 failed; LLM runs 418 of 420 (306 scored, 17 dev check, 95 set aside)
- Failed: 95 LLM runs ended on the account usage limit (no model answer); set aside in `runs/usage_limit/` and rerun (Andrew, 2026-10-26). The batch loop also stopped once with its Claude Code session; one partial trace kept, run redone
- Demo: `python scripts/synth/scored_v4.py eval` prints the v4 metrics table and writes `results/2026-10-25_freeze_v4/table_metrics.md`
- Remaining: Andrew reviews `wip/v4-candidate` and decides on merge
- Bottlenecks: merge of `wip/v4-candidate` waits on Andrew

## 2026-11-02 (build account, session diag-analysis, v3-to-v4 split)
- Done: `python scripts/synth/scored_v4.py decompose` writes `results/2026-10-25_freeze_v4/decompose_v3_v4.md`; README section in `results/2026-10-25_freeze_v4/README.md`. Cached runs only; 0 tracker runs, 0 LLM calls (branch `wip/v4-decompose`)
- Done: diagnostician balanced accuracy v3 0.69, v3 runs under C3 (a) labels 0.75, v4 0.93; on the 48 rods whose label is unchanged, v3 0.74, v4 0.92. Remedy tree 0.81, 0.90, 0.93 (unchanged method). Single agent unchanged rows 0.67 -> 0.64
- Demo: `python scripts/synth/scored_v4.py decompose` prints five columns (v3 labels, C3 a labels, v4, unchanged rows v3 and v4) per method
- Remaining: Andrew decides on merge of `wip/v4-decompose`
- Bottlenecks: none

## 2026-11-02 (build account, rag session, task c024)
- Done: corpus zip checked: 17 of 17 sha256 match `rag_corpus.csv`, no extra file; Baskin2020 DOI filled; 3 papers print no DOI (d4fd350)
- Done: proposal `docs/proposals/2026-11-02_rag.md` committed before any run (b69a95a); amended before any run for glyph-code decoding (Wolverton2002)
- Done: `rag/` (corpus, retrieve, answer, score), `scripts/rag.py`, `tests/test_rag.py` (9597e89). 317 pages, 693 chunks; build 309 s
- Done: gold set `rag/gold.yaml`: 20 answerable over 15 papers, 5 out of corpus, committed before any retrieval (ea43149)
- Done: retrieval on the 20 answerable: BM25 gold page top 1 11, top 5 19; embeddings top 1 8, top 5 14, top 6 15
- Done: RAG 3 repeats, 75 LLM calls (cap 150), 0 errors: correct 11 / 12 / 11 of 20; verified quotes 18 / 17 / 18 of 20; out-of-corpus declines 5 of 5 each (precision and recall 1.0); agreement 21 of 25
- Found: misses are mostly another page of the right paper (5-7 per repeat; in 5 questions the gold page was not in the top 6); a01 unverified in all 3 repeats (control character from the plus-minus sign in the page text); length limits 2
- Done: suite 352 passed, 1 skipped
- Demo: `python scripts/rag.py report` prints the summary and writes `results/2026-11-02_rag/metrics.json` and `per_question.csv`
- Remaining: merge `wip/rag`; Lab report 3 cites `results/2026-11-02_rag/README.md`
- Bottlenecks: none

## 2026-11-02 (build account, dispatcher session, task c023)
- Done: item 40 (2), spec 2026-11-02 A1: real-profile rule, closure not computable -> decline without an agent call (`scripts/real_slice.py` `rule_outcome`); test; suite 327 passed, 1 skipped. c022 first batch re-scored from run 4 records (`scripts/full_batch_agents_report.py --rescore`): 4 windows accept -> decline; 110 accepted, 13 declined, 3 not collected; auditor 91 cleared, 19 flagged. `results/2026-10-25_full_batch_1_agents/`
- Done: item 42, spec A2: README "Run the real slice" (one command, needs, expected wall time)
- Done: item 43, spec A3: proposal `docs/proposals/2026-11-02_dispatcher-eval.md` (10d74c1) before any run; harness `scripts/dispatcher_eval.py` with tests; 25 script and 25 agent batches (S0-S4 x 5 seeds). All finished, budget overrun 0, 0 budget requests. Collected, median of 1189: S1 script 1177 / agent 1187; S2 1111 / 1168; S3 1175 / 1188; S4 1177 / 1177 (retry rule differs: agent 2, script 1). S4 jobs on the persistent-fault root: script 24, agent 36. Agent 37-78 LLM calls per batch. `results/2026-11-02_dispatcher_eval/`
- Failed: 18 agent batches ended on the Claude seat's session limit (2026-11-02 and 2026-11-03), not recorded, rerun; harness now stops on it (98cdb03). 43 of the 60-batch cap used
- Demo: `python scripts/dispatcher_eval.py report` prints one table per scenario from the cached batches
- Remaining: none for c023. Optional: script baseline with 2 retries, as a labelled post-hoc row (new inbox item)
- Bottlenecks: the Claude seat's session limit (about 15-20 agent batches per window)

## 2026-11-03 (build account, rag session, inbox item 4)
- Done: post-hoc re-score of the saved RAG answers against the second reader's alt pages (`docs/reviews/2026-11-03_argon-rag-gold/alt_pages.csv`, 44 agreeing rows); no LLM call. `rag/posthoc.py`, `scripts/rag.py report`
- Done: correct, scored (primary) 11 / 12 / 11 of 20; post hoc 18 / 17 / 18 of 20. Without a05 (ambiguous: Morris1992 3 parameters, Henry2023 4): scored 10 / 11 / 10 of 19, post hoc 17 / 16 / 17 of 19. Agreement post hoc 22 of 25
- Done: `gold_pages` accepts an alt page in another included file (a20, `Nolan2023_supplement`)
- Done: Mullen1998 artefact map exact on all 6 pages (21 plus-minus, 27 micrometre); a01 still unverified 3 of 3 (saved quotes omit the character)
- Done: a17 gold page noted as the Highlights page. Tests 30 passed in `tests/test_rag.py`
- Demo: `python scripts/rag.py report` prints scored and post-hoc metrics and writes `results/2026-11-02_rag/metrics.json` and `per_question.csv`
- Remaining: merge `wip/rag`
- Bottlenecks: none

## 2026-11-03 (build account, session diag-analysis, Argon audit fixes on freeze v4)
- Done: A2-F1, the decompose text and the v4 README now state each method's v3 outcome on stage_log_missing (remedy tree 3/3 and diagnostician 9/9 declined, script 3/3 accepted, single agent 9/9 step limit); `scored_v4.py decompose` regenerated, tables unchanged (9cfa8c0)
- Done: A2-F2, `results/2026-10-25_freeze_v4/labels.md` header reads seeds 26, 27, 28 (`point_v3_at_v4` sets the scoring seeds; v3 rod set pinned for dev check and decompose); `labels.json` byte-identical; dev_check.md and decompose_v3_v4.md unchanged (d9d006c)
- Done: A2-F3, "runs keeping a remedy, accept_clean" counts any status; accepted-only counts in the v3 README (single agent 9 of 21, remedy tree 1 of 1) and the v4 README (single agent 14 of 23, diagnostician 2 of 2) (97b2700)
- Done: Known limits section in the v4 README with counts from the traces: second_root (`use_width_free_ratio` 9/9 per agent, `crop_to_main_root` 0; diagnostician 8 accept_on_decline); single agent `check_report` refused at step 1 in 153/153 runs, 0 of 171 remedy results with check values, 38.1 % of the 528 steps in its 66 step-limit runs; single agent bad_stage_correction 7/9 accepts with closure failing scored good_report; 7 diagnostician runs applied a remedy with no failing check, 0 rolled back (2 accept_clean, 3 accept_repaired, 2 second_root) (e959700)
- Done: decisions entries for the triage and the frozen single-agent limit. No scored result, label, prompt, threshold or remedy changed. Tests 351 passed, 2 skipped
- Demo: `python scripts/synth/scored_v4.py decompose` prints the five-column split; the first paragraph states the per-method v3 outcomes on stage_log_missing
- Remaining: Andrew or the planning account merges `wip/v4-audit-fixes`
- Bottlenecks: none

## 2026-10-25 to 2026-11-05 (build account, real-calib)
- Done: full-batch proposal `docs/proposals/2026-10-25_full-batch.md` (935cfe7): 102 include-yes roots, 2368.1 usable h, 1189 windows
- Done: batch 1, 11 roots, 126 windows: accept 109, decline 14 (4 not computable), failed 3. `results/2026-10-25_full_batch_1/`
- Done: cluster tracking and the whole per-root cluster chain equal to the lab server (2.6e-7 px; checker values equal); decisions 2026-10-25
- Done: storage-only lab server (spec 2026-11-04): `measure/remote_link.py` (one persistent connection, relay through the cluster master), `measure/cluster_compute.py` (Slurm jobs, ledger check before each submit), `RealRunner` `compute: cluster`, `measure/hosts.py` (no compute or Python on a storage-only host), `scripts/remote/check_window.py` (checker in the cluster job); fake-ssh tests. `python -m pytest -q tests`: 376 passed, 2 skipped
- Done: Work 2: the 50 roots collected before the server stop intact after the re-upload (md5); Work 4: cluster checker equal on 5 windows (difference 0.0)
- Done: batch 2, 91 roots, 1063 windows: 90 roots finished; accept 925, decline 102 (18 not computable), failed 34 (33 tracker `arange` errors, 1 logistic-fit error), not run 2 (0727_cc7, stage-table mismatch). Every check from the cluster; the 590 windows checked earlier on this machine re-checked on the cluster (570 identical, 20 new). `results/2026-10-25_full_batch_2/` with `audit/` (170 deletes; fresh md5 pass 1060/1060 tracks, 1063/1063 check JSONs)
- Done: job cap 2 -> 4 (Andrew, 2026-11-04 23:10): about 3 -> 5-6 roots per hour
- Spend since 2026-10-23: $7.24 of $15
- Failed or stopped: lab server down 2026-10-26 to 2026-11-04; VM memory stops 2026-10-26 and 2026-11-04 (resumed from markers, no job lost); dropped lab-server connection 2026-11-05 (reconnected); audit helper bug 2026-11-04 (deletes done and logged, audit rebuilt from `DELETED.log`)
- Rule slip: 2026-10-25 15:03, one `mv` of this session's own upload on the lab server (noted by Andrew, item 9); none since. Whole-root cluster copies were cleared before Andrew confirmed that item 8 covered them (confirmed 2026-10-26)
- Demo: `python scripts/full_batch.py summary --batch 2 --records staging/full_batch_2_cluster` prints the batch-2 table (1063 windows: accept 925, decline 102, failed 34, not run 2)
- Remaining: Andrew: 0727_cc7 (2 windows; staged frames kept on the cluster); merge `wip/real-calib`
- Bottlenecks: none open on this branch

## 2026-11-05 (build account, real-calib, inbox item 18: Argon A5 findings)
- Done: A5-F2: all 170 batch-2 cluster deletes followed a lab-server md5 check (4-26 s before the `rm`); none before. `deletes.csv` `outputs_verified` now holds the pre-delete check time, `verified_from` its source (delete record 113, collection record 7, md5.txt mtime 50); code lines in `results/2026-10-25_full_batch_2/audit/README.md` (69bf6a6, 43ca938)
- Done: A5-F1: 80 moved-copy tracks added to `outputs.csv` (1143 rows, `kind` column); fresh md5 pass: window tracks 1060/1060, moved-copy tracks 80/80, check JSONs 1063/1063 match; `.npz.ok` empty-marker md5 explained (69bf6a6)
- Done: A5-F3: 0727_cc7 check JSONs are failure records (missing track), noted in `outputs.csv`, counted as not run as in `summary.json`
- Done: A5-F4: `ledger.csv` 98 jobs, by job id (adds 5468233, 5468687, 5469410; 5469410 actual $0.067 from sacct); all times with offsets; spend since 2026-10-23 $7.24 of $15 unchanged
- Done: A5-F5: Relay ssh/rsync behind `ssh -O check` with `ControlMaster=no` and the master's ControlPath; `require_master()` before each driver step and cluster submit; tests (0e8e36e)
- Done: A5-F6: `RemoteRunner.sweep_start` refuses a storage-only host before code sync; test fails without the fix (236711b)
- Done: A5-F7: `scripts/full_batch_2_driver.py` + `scripts/remote/full_batch_2_root_job.sh` committed path-free (settings `private/full_batch_2.yaml`); fake-ssh tests `tests/test_full_batch_2_driver.py` (4); `full_batch.py run --batch 2` points to it; batch-2 summary regenerates unchanged (b9976cf)
- Done: tests 382 passed, 2 skipped. No track, check or cluster job run; read-only lab-server and login-node commands only (stat, md5sum, cat, sacct)
- Demo: `python -m pytest -q tests/test_full_batch_2_driver.py tests/test_remote_link.py` (driver order: md5 check before every delete; master down stops before any step); `cat results/2026-10-25_full_batch_2/audit/reverify.md`
- Remaining: merge `wip/real-calib`; Andrew: 0727_cc7 (2 windows; staged frames kept on the cluster)
- Bottlenecks: none on this branch

## 2026-11-12 to 2026-11-14 (build account, dispatcher, task c026)
- Done: proposal `docs/proposals/2026-11-12_batch2-agents.md` before any run (f2ec5be); adapter: remedy tree reads the real profile's gating checks (37d108b); `scripts/batch2_agents.py` (fetch, tree, agents, report) and `scripts/batch2_agents_report.py`; tests `tests/test_batch2_agents.py` (15)
- Done: fixes found in the run: `Link.run` cut large outputs (606 520-byte track returned as 212 992 bytes; ca66ae6); `Link.run` 30 min channel timeout (a dead connection held a window 3 h 50 min); `clear_root` compares `.npz` tracks only; `real_slice.py --audit-only` rebuilds multi-window roots
- Done: 87 batch-2 tracks of the 84 failing windows fetched (md5); VM checker equals batch-2 closure on all 84 (max 4.9e-5 px/h)
- Done: remedy tree on 38 of 84 windows: accepted after repair 9 (smoothing 5, registration 2, disk 1.5x 1, disk 2x 1), declined 28, error 1 (tracker `arange`); 142 remedies tried, 14 kept, 127 rolled back, 1 not available; 148 retracks on cluster CPU; 24 staged-root deletes after md5 checks. Fixed script: 84 declined. `results/2026-11-12_batch2_agents/`
- Not done: diagnostician run (Andrew, 2026-11-14: report what ran); 46 windows not reached by the tree
- Failed or stopped: cluster master down 2026-11-12 16:00 to evening and from 2026-11-13 23:10; Claude Code stopped the background tree for low VM memory 2026-11-13 00:10 (restarted from Andrew's terminal 10:52)
- Spend since 2026-10-23: $7.24 at start, $7.37 at 2026-11-13 20:34; final not read (ledger connection down)
- Demo: `python scripts/batch2_agents.py report --tree staging/c026/tree --agents staging/c026/agents --out results/2026-11-12_batch2_agents` prints `tree 38, diagnostician 0 windows` and writes tables.md, windows.csv, example_traces.md
- Remaining: diagnostician run on the 38 tree windows (cached retracks; `batch2_agents.py agents --tree-windows staging/c026/tree`); tree on the other 46; check the cluster for a staged root left by the stop
- Bottlenecks: cluster connection master (Andrew)

## 2026-10-23 (build account, session lab-report-2)
- Done: spec 2026-10-23 section A items 1-4. Draft `docs/reports/2026-10-30_lab-report-2.md` on wip/lab-report-2 (277d9de): 1-page proposal, related-work note, repo and log section (172 commits on main; 30 since 4ab1c32), progress, demo
- Tests at 2170ca5: 202 passed, 1 failed, 89 s. Failure: tests/test_board.py::test_research_rows_never_in_tracked_files, a research-lane task file outside the repo with a state not in the board's list
- Demo: open `docs/reports/2026-10-30_lab-report-2.md`; 8 `[ANDREW]` marks, listed in docs/agents/status/lab-report-2.md
- Remaining: A5 after the spec-audit SUMMARY.md is marked by Andrew; Andrew resolves marks; ready by Wed 28 Oct
- Bottlenecks: spec audit (A5); Andrew (marks)

## 2026-10-23 (build account, session lab-report-2, inbox item 4)
- Done: inbox item 4 in `docs/reports/2026-10-30_lab-report-2.md`: literature-reviewer agents replaced by the spec audit; root count 102 include-yes; accepted audit findings (evaluation-1, -2, -3, -9; bending-and-tracking-1, -3; kinematics-1; specs-1) added to changes and risks as freeze v3, planned; held-out seeds under v3; Lab report 5 removed, all-roots run moved to the final report; Wed 28 Oct build stop in the plan
- Demo: open `docs/reports/2026-10-30_lab-report-2.md`; 5 `[ANDREW]` marks left, listed in docs/agents/status/lab-report-2.md
- Remaining: freeze v3 results and slice demo from the log; recount commits and rerun tests; finish draft Thu 29 Oct
- Bottlenecks: freeze-v3 session (results); Andrew (remaining marks)

## 2026-10-25 (build account, session freeze-v31, inbox item 9)
- Done: main merged into `wip/lab-report-2`; `docs/reports/2026-10-30_lab-report-2.md` refreshed from the log since 23 Oct with commit hashes (freeze v3, v3.1 stop rule, real closure 19 px/h, ft2 midline, 1000 px tracks, dispatcher, repair-miss analysis); 0060c20 on `wip/lab-report-2`, not merged
- Done: proposal section one printed page (536 words, one table); moved text after it
- Done: factual [ANDREW] marks filled: suite 306 passed, 1 skipped, 89 s; commits 502 on main, 360 since Lab report 1, 549 all branches (recount 30 Oct). Left: 16-root real subset (no results README yet), spec-audit papers
- Demo: `python -m pytest -q tests` prints 306 passed, 1 skipped
- Remaining: Andrew reviews the draft; real-subset line when its README exists
- Bottlenecks: none

## 2026-11-20 (build account, session compound)
- Done: c029 proposal `docs/proposals/2026-11-18_heldout-compound.md`, injectors `measure/render_compound.py` (4 compound, 2 novel faults), 13 tests pass, driver `scripts/synth/heldout_compound.py`, all before any run (fa459b7)
- Done: local VM tracking checked: freeze v4 rod v3_growth_zone_clean_s26 rendered and tracked on the VM against the v4 cache, tracks within 4.2e-13 px, truth within 6.9e-18 (`scripts/synth/local_equivalence.py`)
- Done: c029 novel-fault sizing, seeds 50-51, 16 tracker runs, 0 failed, 320 s: focus_drift 3 px, illumination_flicker 0.1 (510d287)
- Done: c029 label sweep on the VM: 42 of 48 unremedied runs, 0 failed, then stopped (spec 2026-11-20: no tracking on the VM). 64 rods rendered
- Done: c030 proposal `docs/proposals/2026-11-18_auditor-check.md`, 30 batches, 15 plants (seed 1118), views and rule decisions before any LLM run (6150856); repeat 0: 30 auditor runs, all ended with a report
- Demo: `python scripts/synth/auditor_check.py eval` writes `results/2026-11-18_auditor_check/scores.md` (catches and false alarms per kind and repeat)
- Remaining: c030 repeats 1-2 and scores; c029 remaining tracker runs on the cluster via `retrack_queue.py`, labels, methods, README
- Bottlenecks: c029 waits for `retrack_queue.py` on main (dispatcher) and for the register_v2 question (planning)

## 2026-11-20 (build account, dispatcher session, task c027)
- Done: `scripts/retrack_queue.py` (seed, jobs, submit, fetch) with fake-relay tests (a6b0e13); alone on `wip/retrack-queue`, merged to main (2f7725a)
- Done: wave 1 job list, 84 batch-2 failing windows, 461 jobs, worst case $1.674; wave 1b, 10 batch-1 failing windows, 69 jobs, $0.234
- Done: proposal `docs/proposals/2026-11-18_integrated-run.md` committed before any run; `scripts/run_all.py` and tests; 1,189 windows in dispatcher order
- Done: 1,193 base tracks fetched storage -> VM cache, md5 checked, 0 missing (1,159, then 34 after the c028 fix)
- Done: integrated run started 14:01 on cached windows; at 464 records: 403 accepted by rule, 11 declined by rule, 10 declined by the diagnostician, 1 step limit, 39 paused; 175 LLM calls
- Done: wave 1 on the cluster from 14:30: 10 groups, 180 tracks fetched md5 checked, 12 failed (missing output folder; fixed, rerun); registration held (inbox 49), 51 jobs not submitted
- Done: 8 records that used a registered track and 6 roots' auditor runs set aside (`staging/c027/run/voided_register/`); c026 leftover staged root cleared after its md5 check, one missing c026 retrack copied to storage first
- Failed: one base-track fetch stopped on an SSH rekey timeout (Link.run fixed); one fetch hung after 17:06 until 22:56 (link); the run stopped once on the seat's session limit (auditor trace set aside)
- Demo: `python scripts/run_all.py windows` prints `1189 windows, 102 roots; batch {2: 1061, 1: 126, 'none': 2}`
- Remaining: wave-1 groups until nothing waits; rerun paused windows; register_v2 retracks after the fix; tree baseline (B4); fresh demo 0708_c4 (B5); report (B7-B9) by Thu 26 Nov 20:00
- Bottlenecks: cluster master up for the cycle (Andrew); register_v2 (real-calib, c031)

## 2026-11-20 (build account, session real-calib, inbox item 19)
- Done: cause of the batch-2 `arange: cannot compute length` crash: tip point edge-frozen in every frame -> all arc lengths NaN -> `np.arange(0, NaN)` in `measure/record.py` `derive()`. Not a tracker error; tracks complete (md5 match)
- Done: fix and reproducing test (dc1cfe6); test fails before, passes after
- Done: equivalence, 5 batch-2 windows (one per condition): 5 of 5 records identical; no retrack needed
- Done: 21 of 33 arange windows checked on this machine from their batch-2 tracks: 21 not computable (decline by rule). 12 have tracks only on storage
- Tests: 399 passed, 2 skipped, 2 failed (`tests/test_board.py`: task files on main other than c028 use state `open`, not a board state), 262 s
- Demo: `python -m pytest tests/test_record_tracker.py` -> 5 passed; `results/2026-11-20_arange_fix/README.md`
- Remaining: C3 replanned (no retracks): checker on the 12 storage tracks, rows in batch 2 `windows.csv`; 0721_m5__w0-2 has no track (logistic fit error)
- Bottlenecks: planning (C3 plan); dispatcher (c027 board state)

## 2026-11-20 (build account, session real-calib, inbox items 20-21)
- Done: merged origin/main (a67866f); C3 as replanned: 12 batch-2 tracks copied from storage, read only, 12 of 12 md5 equal to the audit
- Done: `scripts/check_after_fix.py`: checker on the 33 arange windows on this machine, 33 not computable; 33 rows appended to `results/2026-10-25_full_batch_2/windows.csv` with `checked_after_fix` yes, 1061 batch-2 rows unchanged; rerun writes the same file
- Done: test `tests/test_check_after_fix.py` (rows kept, appended, rerun same); c028 done; c031 host field fixed for the board
- Demo: `QB_TRACKER=<tracker> python scripts/check_after_fix.py --tracks staging/tracks_real_fb2` -> 33 checked, 33 not computable
- Remaining: item 22 (c031, register_frames fix): proposal, diagnosis on the flagged c027 window, register_v2, integrity check; cluster runs after retrack_queue.py is on main
- Bottlenecks: `tests/test_board.py` fails on c027's host field (dispatcher); retrack_queue.py on main (dispatcher)

## 2026-11-20 (build account, session real-calib, inbox items 22-23)
- Done: proposal `docs/proposals/2026-11-20_registration-fix.md` before any run; flagged window found: 0711_c5__w6-8, c027, `st1_reg2p1075`
- Done: integrity check `checker/checks.py` `track_integrity` (336be10); flagged window: registered track 798 inversions, gap ratio 6.43, lateral 15.26 px; base track 3, 1.76, 1.03 px
- Done: thresholds by rule from 27 freeze v4 tracks: inversions 0, gap ratio 2.4, lateral 0.081 px (4ec36af); batch-1 base tracks: 0 of 115 pass all (lateral 0 of 115)
- Done: `register_frames_v2` and wiring (ea255ed and next); synthetic test: direct 0.03 deg error vs chained 1.2 deg; `scripts/remote/register_diag.py` written and tested, not run
- Tests: agents env 421 passed, 3 skipped after merging main (08de5b4); register tests 5 passed in the tracker env
- Demo: `python scripts/integrity_thresholds.py report --tracks staging/tracks_real_fb1 --out x.json` -> 115 tracks, 0 pass all
- Remaining: register_v2 and integrity check merged to main; R1 per-pair cluster job; R5 synthetic regression on the cluster
- Bottlenecks: Andrew (lateral threshold); planning (merge; job kind for register_diag); compound (synthetic-rod job kind)

## 2026-11-21 (build account, session compound)
- Done: c030 complete: 90 LLM auditor runs, 382 calls, 3.09 M tokens in; LLM catches 9, 8, 9 of 15 planted errors (closure_relabelled 12/12, other_rod_track 12/12, wrong_unit 0/12, doubled_frame 2/9), false alarms 20-25 of 225; rule auditor 15/15, 55/225 false alarms; Fleiss kappa 0.836. `results/2026-11-18_auditor_check/README.md`
- Done: synthetic-rod job kind `scripts/rod_jobs.py` with 8 fake-cluster tests (e213ddb; branch `wip/rod-jobs` ready to merge); c029 cluster vs VM equivalence on 2 rods 3.5e-7 and 1.5e-12 px (limit 1e-6)
- Done: c029 label runs on the cluster: 852 non-register runs submitted (array 7418923, 48 tasks, worst case $0.58), 329 fetched before the storage link reset and the cluster master went down (10:20)
- Demo: `python scripts/synth/compound_queue.py jobs` prints the c029 runs not cached (825, incl. about 300 register_v2 states)
- Remaining: fetch the 523 queued runs; submit the register_v2 states; labels committed; rules, diagnostician and single agent (3 repeats); c029 README by Thu 26 Nov 20:00
- Bottlenecks: cluster connection master (Andrew)

## 2026-11-21 (build account, dispatcher session, task c027)
- Done: run pass over all 1,189 windows: 1,034 accepted by rule, 58 declined by rule, 23 declined by the diagnostician (no remedy tried), 74 paused; 55 roots audited; 491 LLM calls
- Done: wave 1 to 16 groups, 378 tracks fetched md5 checked; cycle stopped 10:18 on master down (from about 01:00)
- Done: register_v2 job lists (97 register_v2 jobs, worst case $1.19 with the rest); v1 held; remedy hold until the integrity gate (12 records set aside); stuck-task and requeue-once rules with tests (15 passed)
- Failed: 2-hourly status pusher never pushed (`sleep 7200` hung in a hidden process); replaced by a push inside the cycle
- Demo: `python staging/c027/tools/counts.py` is local; `python scripts/run_all.py windows` prints the window count
- Remaining: master up -> cycle (cc7 clear, register_v2 and remaining retracks); integrity gate on main -> rerun paused windows with the diagnostician; tree baseline; fresh demo; report by Thu 26 Nov 20:00
- Bottlenecks: cluster master (Andrew); integrity gate option A (real-calib)

## 2026-11-21 (build account, session real-calib, inbox items 24-25)
- Done: option A integrity gate: `checker/checks.py` `relative_integrity`; k from 9 freeze v4 repaired/base pairs: inversions 1.5, gap ratio 1.5, lateral 3.0 (`config/integrity_relative_k.yaml`); 8 integrity tests pass; committed before any real remedied track was scored
- Done: check on 44 c027 register_frames v1 tracks vs their base: batch 1 1 of 7 pass, batch 2 16 of 37; flagged 0711_c5__w6-8 fails (inversions ratio 200)
- Failed: R1 job not submitted; cluster master check failed 10:23
- Demo: `python scripts/integrity_thresholds.py relative --cache <freeze v4 cache>` -> k 1.5, 1.5, 3.0
- Remaining: R1 sbatch when the master is open; flagged window v2 through the gate; R5 with compound's rod job kind
- Bottlenecks: Andrew (cluster master); compound (rod job kind on main)

## 2026-11-22 (build account, session compound)
- Done: c029 label runs on the cluster complete: 1,307 fetched over 3 arrays (7418923, 7845308, 7852409), 5 runs failed in every submit (tracker errors), cluster CPU; storage link reset and master down on 21 Nov, resumed 22 Nov
- Done: c029 labels before any method run (a9445d2): 24 rods, accept_repaired 4 (focus_drift), decline 20; all-decline 20 of 24
- Done: merged main (option A integrity gate in Slice.apply_remedy, register_v2); suite 460 passed, 3 skipped
- Done: c029 rule methods: 47 of 48 runs, 1 paused (3-step state submitted, array 7853647); deterministic 47 of 47. LLM methods started 17:15 (144 runs planned, cap 450)
- Demo: `python scripts/synth/heldout_compound.py labels` prints the label table
- Remaining: fetch paused states and rerun paused runs; LLM methods to the end; `eval` (scores), README `results/2026-11-18_heldout_compound/`, decisions
- Bottlenecks: none

## 2026-11-22 (build account, session compound, evening)
- Done: c029 LLM methods complete: diagnostician and single agent, 3 repeats, 144 runs (7596bfc and later); 9 runs ended by the account session limit set aside; runner restarted twice (session limit 18:34, dirty tree 20:14)
- Done: c029 remedy tree 48 of 48 (paused drift_jitter s41 redone after its 3-step state was fetched); rule second runs identical 48 of 48
- Done: c029 eval and README `results/2026-11-18_heldout_compound/README.md`: balanced accuracy tree 0.70, diagnostician 0.47, single agent 0.06, script 0.00, all-decline 0.50; 153 of 450 agent runs; 1,031 `claude -p` calls
- Done: flicker note (inbox 10 step 1): not a generator bug; tracker matches raw intensity
- Done: c029b proposal (bd3c2ce), MILD renderer entries with tests (18 passed), `heldout_supplement.py`, `compound_queue.py --set c029b` (19 tests passed); 96 renders on the VM; unremedied array 7872119 submitted (96 runs, worst case $1.15)
- Demo: `python scripts/synth/heldout_compound.py eval` writes `table_metrics.md` for c029
- Remaining: c029b remedied array, labels and selection committed; c029b methods (cap 150); supplement README by Thu 26 Nov 20:00
- Bottlenecks: cluster connection master (Andrew) for the c029b label arrays

## 2026-11-22 (build account, session real-calib, inbox item 26)
- Done: merged origin/main (f12675c); own cluster work, code and stage folders for c031 (config git-ignored)
- Done: R5 `scripts/synth/register_v2_regression.py`: 6 freeze v4 register rods and moved copies re-rendered (truth equal within 1e-12), 12 tracker runs in one cluster array (7840638) through `scripts/rod_jobs.py`, 12 fetched, 0 failed, worst case $0.144
- Result: v1 repairs 6 of 6, register_v2 3 of 6; v2 closure lower on all 6 (0.04-0.22 px/h), v2 rigid invariance higher on all 6 and over 2.0 %/h on 3 (2.72, 2.75, 3.88); all 12 good against truth; all v2 plausible; option A gate passes all 12
- Done: R1 job submitted (7841039, root 0711_c5 staged in the c031 stage folder, 10.7 GB); running at 14:45
- Demo: `python scripts/synth/register_v2_regression.py report` -> the table in `results/2026-11-20_registration_fix/regression.md`
- Remaining: fetch R1; clear the staged root after the output is md5-checked on storage; flagged window v2 through the gate; decisions; ready to merge
- Bottlenecks: Andrew (R5 result: v2 vs v1 on rigid invariance); dispatcher (flagged window v2 track)

## 2026-11-22 (build account, session real-calib, inbox item 27)
- Done: merged origin/main (49bc3c1); R1 job 7841039 COMPLETED, output fetched (md5 equal on cluster, storage, VM)
- Result R1: v1's 9.23 deg is the sum of 79 pair rotations (mean 0.117 deg, largest 1.0 deg, pair ECC min 0.967); direct-to-frame-0 fit erratic on frames 1-20 (up to 6.0 deg), ECC fails on 59 of 79 frames, plausible false
- Done: staged root 0711_c5 deleted on the cluster (5.3 GB) after the md5 check, logged in DELETED.log
- Done: R5 README states the known limit (Andrew keeps register_v2); decisions
- Tests: 35 passed (integrity, executors, check_after_fix, record tests)
- Demo: `results/2026-11-20_registration_fix/README.md` sections R1 and R5
- Remaining: flagged window register_v2 track through the option A gate when dispatcher has fetched it; then ready to merge
- Bottlenecks: dispatcher (register_v2 retracks in its c027 cycle)

## 2026-11-22 (build account, session real-calib, inbox item 27, end)
- Done: flagged window 0711_c5__w6-8 register_v2 track (dispatcher c027, job 7859132 task 4, md5 ac89fc29 at fetch and here) through the option A gate: inversions ratio 414.3, gap ratio 6.85, lateral 79.5, plausible no (6.02 deg over 2 deg): fail. v1: 199.8, 3.65, 14.9: fail. `results/2026-11-20_registration_fix/flagged_window_gate.json`
- Demo: `python scripts/integrity_thresholds.py pairs --pairs <csv> --out <json>` -> per-pair ratios and gate; README section "Integrity gate, option A"
- Remaining: none for c031; ready to merge
- Bottlenecks: none

## 2026-11-22 (build account, session real-calib, inbox item 29)
- Done: c032 VM supervisor, build and test only: `scripts/ops/supervisor.ps1`, `scripts/ops/register_detached.ps1`, `scripts/ops/install_supervisor.ps1` (not run); `tests/test_supervisor.py` 12 passed in 86 s (fake clock, fake process table, fake memory, stub agents.ps1, temporary bare origin); `tests/test_ops.py`, `tests/test_board.py` 18 passed
- Demo: `powershell -File scripts/ops/supervisor.ps1 -Once` -> one heartbeat line on `ops/heartbeat`, e.g. `2026-11-22 22:00 free=8.0GB dispatcher=exited real-calib=exited,pending:inbox compound=exited start=real-calib dead=none`
- Remaining: switch-over after the c027 cut-off (Thu 26 Nov 12:00) on a planning inbox item
- Bottlenecks: none

## 2026-11-23 (build account, session audit)
- Done: c033 independent audit per spec 2026-11-23_audit, sections 1-7, read-only; `results/2026-11-23_audit/README.md`, `findings.csv`, `s1_rules.md` to `s7_repro.md`, scripts in `scripts/`
- Done: 62 findings: 5 blocker, 12 major, 45 minor. Blockers are wording and counts in Lab reports 2 and 3 (S3-5, S6-2, S6-3, S6-4, S6-9)
- Done: all recomputable tables in integrated run, held-out compound (and supplement), auditor check, registration fix and freeze v4 match their READMEs; spend peak $8.51 of $15; no secrets, no lab-server deletes, no lab-server jobs after 2026-11-04
- Demo: `python results/2026-11-23_audit/scripts/merge_findings.py` (run inside that folder) prints counts by section and severity and rewrites `findings.csv`
- Remaining: Andrew reviews findings; planning account turns accepted ones into fixes
- Bottlenecks: history-level findings S1-1, S1-2, S1-5 need Andrew's decision before the repo goes public

## 2026-11-23 (build account, session compound)
- Done: c029b labels and selected 20 committed (701442d): 48 labelled clean 7, repaired 19, decline 22; selected 4/10/6
- Done: c029b rule methods: script 20 of 20, remedy tree 19 of 20 (1 paused, third state st1_r28 in array 7919315)
- Done: c029b LLM runner stopped 04:57 on the account usage limit (2 runs set aside), restarted 06:53
- Done: inbox 12: c029b missing-state runs set aside in `runs/missing_state/`, redone once cached (ba032f6; test_heldout_supplement 22 passed with render tests); c029 README gives metrics with and without its 3 such runs (679a3e9)
- Done: arrays 7908864, 7908996 fetched (4 of 4); array 7919315 submitted (2 runs, worst case $0.024)
- Demo: `python scripts/synth/heldout_supplement.py eval` writes `supplement/table_metrics.md` once all runs exist
- Remaining: finish c029b LLM runs (about 24 left); fetch 7919315, rerun remedy tree; eval; supplement README by Thu 26 Nov 20:00
- Bottlenecks: cluster connection master (Andrew) for array 7919315

## 2026-11-23 (build account, session compound, morning)
- Done: c029b LLM runs complete: diagnostician 60 of 60, single agent 60 of 60, 0 harness errors; runner ended 07:11 (715ec33)
- Done: array 7919315 fetched (2 of 2); remedy tree low_texture_fast_mild s60 paused on a fourth state (st1_r21_mask); array 7925321 submitted 07:49 (2 runs, worst case $0.024)
- Done: detached loop `staging/c029b_tail.ps1` (git-ignored) fetches, reruns `rules`, submits a further paused state if needed (max 3)
- Demo: `python scripts/synth/heldout_supplement.py eval` writes `supplement/table_metrics.md` (19 of 20 remedy-tree runs so far; not committed)
- Remaining: fetch 7925321, last remedy-tree run, eval, supplement README by Thu 26 Nov 20:00
- Bottlenecks: cluster queue for array 7925321; connection master (Andrew)

## 2026-11-23 (build account, session compound, late morning)
- Done: array 7925321 fetched 09:53; remedy tree low_texture_fast_mild s60 written, second run identical; remedy tree 20 of 20 (rule second runs identical 40 of 40)
- Done: c029b eval, 20 rods (clean 4, repaired 10, decline 6): overall accuracy remedy tree 0.75, diagnostician 0.48 (0.45-0.50), single agent 0.35 (0.30-0.40), script 0.30, all-decline 0.30; balanced 0.77 / 0.60 / 0.43 / 0.40 / 0.33
- Done: `results/2026-11-18_heldout_compound/supplement/README.md`; 120 scored agent runs plus 4 set aside, 124 of 150; `claude -p` calls 285 and 394; task c029b done
- Demo: `python scripts/synth/heldout_supplement.py eval` prints the c029b metrics table above
- Remaining: none on c029/c029b/c030; wait for inbox
- Bottlenecks: none

## 2026-11-23 (build account, session compound, task c037)
- Done: dated correction blocks (c033 audit, 2026-11-23) appended to `docs/reports/2026-11-01_lab-report-2.md` (10 items) and `docs/reports/2026-11-15_lab-report-3.md` (8 items); original text unchanged (2f33bd6)
- Done: `docs/reports/corrections_for_lab_report_4.md`: 17 rows for submitted reports, 3 findings not in a block (decisions :159, README S6-11, S6-12), S5-1 cap-unit disclosure (c029 153 of 450 runs, 1,031 calls; c030 90 of 150 runs, 382 calls) (c72e231)
- Demo: `tail -14 docs/reports/2026-11-01_lab-report-2.md` prints the LR2 correction block
- Remaining: merge `wip/report-corrections`; Andrew: S6-8 (keep or drop the base-net figure), decisions :159 ratio, README S6-11/S6-12, S6-1 draft note
- Bottlenecks: none. No runs; pytest not run (no runs in this item)

## 2026-11-23 (build account, dispatcher session, task c027)
- Done: tree rounds (B4) ended 05:48 after 8 rounds; the 2 jobs of 0708_m1__w10-12 failed twice and were not requeued
- Done: `run_all.py --roots` for the B5 demo, with a test (57044f4)
- Done: B5 demo of 0708_c4 started 06:47: root staged (5,347 MB) to a new cluster folder; GPU job 7918920 (worst case $0.252; ledger $8.50 of $15)
- Done: tree reruns the 38 c026-reached windows with register_v2 and the integrity gate (3c43f44); first pass 7 accept, 27 decline, 3 paused
- Done: report drops host folders from cluster error lines; draft tables, windows.csv, failure modes, example traces in `results/2026-11-18_integrated_run/`
- Demo: `python scripts/run_all.py report --run staging/c027/run --tree staging/c027/tree --out results/2026-11-18_integrated_run` writes tables.md: integrated 1034 accepted, 2 accepted after repair, 85 declined by agent; tree 12 accepted after repair, 78 declined
- Remaining: demo collect, agents and auditor on 0708_c4, compare with the c027 run; tree rescore rounds; results README (B9) by Thu 26 Nov 20:00
- Bottlenecks: none

## 2026-11-23 (build account, dispatcher, session 08:00)
- Done: B5 demo of 0708_c4 finished: GPU job collected 07:17 (12 tracks, md5 checked); agents and auditor 07:19-07:23, 22 LLM calls
- Done: demo vs cached run: same outcome 12 of 12 windows, closure equal, same auditor flag (r07 summary outlier); wall time staging 2.6 min, cluster job 27.8 min, fetch 0.1 min, agents 3.5 min
- Done: `run_all.py report --demo` writes demo.md, with a test (2354ee4); suite 451 passed, 3 skipped, 2 failed (test_board, old c032 file on this branch; fixed on main)
- Done: tree rescore rounds ended 07:20: 3 windows stay paused (0708_m1, 0714_c9, 0727_cc6, all 10-12 h; retracks failed twice)
- Done: results README for c027 (B7-B9)
- Demo: `python scripts/run_all.py report --run staging/c027/run --tree staging/c027/tree --out results/2026-11-18_integrated_run --demo staging/c027/demo --roots 0708_c4` prints `demo: same outcome 12 of 12 windows`
- Remaining: at Thu 26 Nov 12:00 `run_all.py audit --final-now` for 0708_m9, 0721_m5, 0727_cc7, rerun report, status ready to merge
- Bottlenecks: none; waiting for the cut-off

## 2026-11-23 (build account, dispatcher, session 13:10)
- Done: inbox 60: `run_all.py audit --out staging/c027/run --final-now --llm-cap 1300` (detached, 13:10-13:12): 0708_m9 and 0721_m5 audited over 11 of 12 windows each, 4 LLM calls each; 0727_cc7 not audited (both windows paused, no final window)
- Done: report rerun: auditor 101 runs, 447 calls; all traces 1,015 calls of 1,300; auditor flags 245 (was 240); report line names the cap raise
- Done: results README: audit command, final-now line, known limits updated
- Done: suite 485 passed, 3 skipped, 2 failed (test_board: `tasks/c033-audit.md` host field from main does not parse)
- Demo: `python scripts/run_all.py report --run staging/c027/run --tree staging/c027/tree --out results/2026-11-18_integrated_run --demo staging/c027/demo --roots 0708_c4` writes tables.md with `Auditor: 101 runs, 447 calls`
- Remaining: planning merges wip/dispatcher; idle after that
- Bottlenecks: none

## 2026-11-23 (build account, dispatcher, session 16:40)
- Done: inbox 61, task c036 on `wip/audit-fixes` (from origin/main 8da5056)
- Done: S1-3, S1-4: `scripts/mask_bio.py --apply` masked real-root biology values in 61 tracked files; report masker covers `strain_rate`; `tests/test_no_real_bio_values.py` (1b6074c)
- Done: S2-1: integrity gate fails frames with < 3 centre points (`integrity_lost_frames`), measures order and gaps across lost points, fails NaN values; 5 tests (97846cf). Impact over 2,819 cached remedied tracks (c027, c029, c029b, freeze v4): 2 change, both c027 0721_c3__w2-4 tree steps, fail -> pass; outcome unchanged (closure 151 px/h still fails)
- Done: S3-1: real frame_quality reference from 23 in-rule windows (texture median 0.0641, focus median 0.0285); 2 of 102 scored frame values lie between old and new median (20e5af3)
- Done: S6-3, S7-1, S7-2: 2 READMEs, full run_batch commands, real-subset commands read `staging/c019/real_subset_runs/` and write with `--out`; rerun reproduces committed files (ccd1d56)
- Done: suite 506 passed, 3 skipped
- Demo: `python scripts/mask_bio.py` prints `0 files with values`; results in `results/2026-11-23_audit_fixes/README.md`
- Remaining: planning merges wip/audit-fixes; Andrew rules on the masked proposal line
- Bottlenecks: none

## 2026-11-23 (build account, dispatcher, session 22:15)
- Done: inbox 62 part 1: `scripts/mask_bio.py` reviewed exemption list (file, exact phrase, decision date); flank-difference range in `docs/proposals/2026-10-23_real-midline-smoothing.md` unmasked as a check value; 2 tests (exemption matches exactly one place; covers only its phrase in its file); suite 508 passed, 3 skipped
- Done: inbox 62 part 2 / 63: new archive folder created on the lab server (mkdir only; location in private/); 4 tars and MD5SUMS copied over one ssh connection; `md5sum -c` on the server: 4 of 4 OK; no delete or rename
  - real_subset_035e8fc.tar 8f8d1f269da5d3ab90f0f3c3be6a6087; real_subset_2ea98bd.tar 1c7c1671577ca40d2b8302f8fa801e3a; real_subset_97f2eb0.tar fdcffd795d2be52b0bdc174ca6f6f0c5; real_subset_runs_vm.tar cfc5c6b7c87bc01697283e383949a8ac
- Demo: `python scripts/board.py` shows c036 in review (ready to merge)
- Remaining: planning merges wip/audit-fixes; history rewrite (planning/Andrew)
- Bottlenecks: none

## 2026-11-23 (build account, session real-calib, inbox item 30)
- Done: proposal `docs/proposals/2026-11-23_zone-checks.md` before any run (e385ae2); amended before any v4 or real record: plateau tip speed along the midline (f5cc997)
- Done: `checker/zone_checks.py` (plateau, particle path), `tests/test_zone_checks.py` 10 passed; `scripts/zone_checks.py`
- Done: synthetic, freeze v4 seeds 26-28: thresholds from 18 clean base tracks committed before the real run (3cf728b): plateau_regr 8.5 %/h, plateau_speed 0.018, pp_rms_rel 0.0044, pp_max_rel 0.0063
- Done: particle path flags 15 of 15 at every shift (-60 to +60 px); plateau 0 of 15 at every shift; false alarms 0 of 18 clean, 0 of 9 repaired
- Done: real, 1,189 c027 windows from the cache (1,186 computed, 3 paused without a track): either check flags 1,034 of 1,034 accepted base tracks; pp_rms_rel median 0.030 (7x the threshold). Largest residuals are a common offset: change of the first chain point's distance from the midline tip (corr -1.00); over 15 px on 143 of 1,127. No outcome changed
- Tests: 487 passed, 3 skipped without test_board.py, 198 s; test_board.py 8 passed, 2 failed on main's c033-audit.md host field (comma inside parentheses), not this branch
- Demo: `python scripts/zone_checks.py thresholds` -> same thresholds; writes `results/2026-11-23_zone_checks/synthetic.md`
- Remaining: merge; a real threshold only with a real reference set and Andrew's approval
- Bottlenecks: none
- Done (inbox 31): on-record shift confirmed as the fault set (amendment 6810f3a withdrawn); README limit added: fault model is an arc-length offset of the profile, not a zone misplaced by another tracker error. Main merged (b22e799; conflict markers removed in the next commit). No run, no cluster job

## 2026-11-23 (build account, session real-calib, inbox item 32, c035)
- Done: proposal `docs/proposals/2026-11-23_zone-reference.md` before the draw (bcf0733): seed 20261123, strata 5/4/5/5/5 by condition, one window per root, threshold rule on clean windows, step 1 stop rule
- Done: residual split in `checker/zone_checks.py` (`pp_common_*`, `pp_shape_*`); synthetic re-run (b3e4e90): shape flags 15 of 15 at every shift -60 to +60 px, 0 of 18 clean, 0 of 9 repaired (synthetic shape threshold 0.0019; shifted 0.045-0.18). c034 values reproduced 117 of 117
- Done: 24 accepted c027 windows drawn (`results/2026-11-23_zone_reference/sample.csv`)
- Done: 24 overlays in staging (not pushed), 3 frames per window plus tip-region zoom; frames read from storage read-only and deleted after use (ee01809)
- Tests: 502 passed, 3 skipped (full suite, 202 s)
- Demo: `python scripts/zone_reference.py synthetic --cache <freeze v4 track cache>` -> writes `results/2026-11-23_zone_reference/synthetic.md`, stop rule met
- Remaining: Andrew's labels; thresholds (Andrew approves); apply to all c027 windows; README, decisions; ready to merge by Fri 27 Nov 12:00
- Bottlenecks: labels, on Andrew

## 2026-11-23 (build account, session real-calib, inbox item 33, c035)
- Done: extension rule committed in the proposal before the draw (c452959): 126 more, seed 20261124, largest-remainder strata 45/5/36/33/7, at most 2 windows per root
- Done: `scripts/zone_reference.py extend`, `append_labels`; tests `tests/test_zone_reference.py` 6 passed
- Done: refactored draw reproduces the first 24 windows exactly; extension drawn, 150 windows (b7d30ac)
- Running: overlays for windows 25-150, detached job, one window at a time, raw frames deleted after use
- Remaining: Andrew labels 25-150; thresholds on all 150 (fewer than 30 clean: say so first); apply; README
- Bottlenecks: none until the overlays are done
- Done: overlays for windows 25-150 (detached job): 150 of 150 made, none failed, raw frames deleted; index and labels.csv hold 150 rows, first 24 labels kept (21 clean, 3 not clean)
- Demo: `python scripts/ops/label_server.py <worktree>/staging/c035_overlays` serves the 150 overlays for labelling at http://127.0.0.1:8765
- Bottlenecks: Andrew labels windows 25-150; thresholds wait for that

## 2026-11-23 (build account, session real-calib, c035 step 5)
- Done: Andrew's labels read: 150 windows, 130 clean, 20 not clean
- Done: `scripts/zone_reference.py thresholds`; `tests/test_zone_reference.py` 7 passed, with `tests/test_zone_checks.py` 19 passed (83752a4)
- Done: thresholds by the proposal rule: `pp_shape_rel` 0.14, `pp_common_rel` 0.5; reference set: shape 0 of 130 clean and 1 of 20 not clean over; common 1 of 130 clean and 0 of 20 not clean over
- Done: synthetic at shape 0.14 (information): +-60 px 15 of 15, +-30 and +-15 px 0 of 15, clean 0 of 15, repaired 0 of 9
- Demo: `python scripts/zone_reference.py thresholds --cache <c027 track cache>` -> prints the two thresholds; writes `results/2026-11-23_zone_reference/thresholds.md`, `reference.csv`
- Remaining: Andrew approves; config file; step 6 apply to 1,189 c027 windows; README, decisions; ready to merge by Fri 27 Nov 12:00
- Bottlenecks: threshold approval, on Andrew

## 2026-11-23 (build account, session real-calib, c035 steps 6-7, inbox 34)
- Done: thresholds approved by Andrew written to `config/zone_reference_thresholds.yaml`; `scripts/zone_reference.py apply`, `curve`; `particle_path(slide_px=...)` injection; tests `tests/test_zone_reference.py` 9 passed, `tests/test_zone_checks.py` 12 passed (1a023ff)
- Done: curve sizes committed in README before the run (1a023ff); run 47 s
- Done: step 6 on 1,189 c027 windows (1,191 tracks, 3 not cached), 42 s: accepted base 8 of 1,034 flagged (shape 3, common 5); declined by agent 11 of 85
- Done: detection curve, 130 clean windows: false alarms shape 0, common 1; shape caught 2 of 130 at 15-30 px, 10 at 60 px, 101 at 90 px; common caught 90 of 130 at 4 patch spacings toward the tip, 11 away; no size caught in 90 % of windows in both directions
- Demo: `python scripts/zone_reference.py curve --cache <c027 track cache>` -> writes `results/2026-11-23_zone_reference/curve.md`
- Remaining: merge; gating of the zone checks is future work
- Bottlenecks: none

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
