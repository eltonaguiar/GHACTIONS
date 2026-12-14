# badge-only T185 - `ml-staleness-watchdog`

- run: [49299977219](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49299977219)
- event: schedule created `2026-12-14T13:42:18Z` (conclusion: success)
- **Verdict:** GREEN_VERIFIED_WITH_WARNINGS
- cited (runtime log line, verbatim): `2026-12-14T13:42:59.2954791Z Summary: 10 fresh, 0 stale, 2 missing, 0 skipped`
- supporting: `2026-12-14T13:42:59.2947906Z   [MISS] ml_gatekeeper/models/gatekeeper_model.joblib                           age=n/a      source=fs`
- supporting: `2026-12-14T13:42:59.2949887Z   [MISS] ml_crypto_predictor/enhanced_models/feedback_training_report.json      age=n/a      source=fs`
- supporting: `2026-12-14T13:42:59.3226072Z fresh=10 stale=0 missing=2 skipped=0`
- note: Freshness check really ran (threshold 7.0d) and uploaded its 636-byte report artifact. Warning: 2 tracked artifacts are MISSING (gatekeeper_model.joblib, feedback_training_report.json) yet the workflow is green; same 2 MISS on 2026-12-13 (49116608182). Only stale >0 fails. The second missing file is part of the ML feedback chain in #2304.
- run id resolved from this workflow's own `ml-staleness-watchdog.yml` runs endpoint
- reviewer: hermes-deepseek-flash 2026-12-14 12:09 EST
