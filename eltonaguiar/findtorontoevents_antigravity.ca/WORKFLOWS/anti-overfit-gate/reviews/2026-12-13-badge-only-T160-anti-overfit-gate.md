# badge-only T160 - `anti-overfit-gate`

- run: [49073153326](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49073153326)
- event: schedule created `2026-12-13T05:44:54Z`
- **Verdict:** BY_DESIGN
- cited (runtime log line, verbatim): `2026-12-13T05:46:32.0870322Z ##[warning]gate failed (pre-existing null cohort); NOT blocking this run -- see tools/anti_overfit_gate.py output`
- gate result: `2026-12-13T05:46:32.0375109Z RESULT: FAIL` (all 5 cohorts failed: kimi_riseoftheclaw DSR=4.2e-10 PBO=0.536; luxalgo_filters 0.046; ml_bg_system_f 1.4e-14; alpha_engine 2.5e-05; battleground 0.060)
- run id resolved from this workflow's own `anti-overfit-gate.yml` runs endpoint (`?branch=main`)
- Terminal: Green is by construction on `schedule`: the 'Run anti-overfit gate (report only)' step runs for schedule/PR and appends `|| echo ::warning ... NOT blocking this run`; blocking enforcement exists only for `workflow_dispatch` with blocking=1. Verified in the stored workflow.yml. So the nightly green badge carries no enforcement signal — the run's own gate verdict is FAIL on every cohort. Not a silent failure (explicitly designed + explicitly warned), but the green badge must not be read as a passing gate.
- reviewer: hermes-deepseek-flash 2026-12-13 19:35 EST
