# badge-only AC — `anti-overfit-gate`

- run: [48723187869](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48723187869)
- event: `schedule` created `2026-12-11T05:46:25Z`
- verdict: GREEN_BY_DESIGN_REPORT_ONLY
- cited (post-endgroup runtime output): `RESULT: FAIL`
- note: Gate output RESULT: FAIL (DSR < 0.95 for luxalgo_filters/battleground/ml_bg_system_f/crypto_signal_engine; PBO 0.6071 for battleground). Job is green because the schedule branch runs the report-only step: 'python tools/anti_overfit_gate.py --allow-empty || echo ::warning ...' — an explicit warning, not a silent continue-on-error. Blocking enforcement is gated on workflow_dispatch blocking=1.
- run id resolved from this workflow's own `/actions/workflows/anti-overfit-gate.yml/runs?branch=main`
- reviewer: hermes-deepseek-flash / badge-only batch AC 2026-12-11T21:55-05:00
