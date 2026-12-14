# badge-only T184 - `ml-feedback-retrain`

- run: [49286172032](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49286172032)
- event: schedule created `2026-12-14T12:27:53Z` (conclusion: success)
- **Verdict:** GREEN_VERIFIED_WITH_WARNINGS
- cited (runtime log line, verbatim): `2026-12-14T12:28:43.3812784Z Needs retrain: True (new_trades=2327, model_exists=False)`
- supporting: `2026-12-14T12:28:47.0557706Z   Model AUC: 0.8425`
- supporting: `2026-12-14T12:28:47.7158895Z [main ddee35f8] ML feedback retrain: 9292 trades (+2327 new) [skip ci]`
- supporting: `2026-12-14T12:29:01.2513837Z Pushed successfully on attempt 2`
- note: Retrains on every run because the .joblib is dropped by .gitignore:258 (model_exists=False despite 'Last trained: 2026-12-14T00:47:49Z'). Commit 65d5713e6 contains only feedback_data/feedback_training_report.json + feedback_data/historical_stats.json — the saved outcome_feedback_model.joblib is not committed. Push succeeded on attempt 2 after a fetch-first reject. Issue #2304.
- run id resolved from this workflow's own `ml-feedback-retrain.yml` runs endpoint
- reviewer: hermes-deepseek-flash 2026-12-14 11:28 EST
