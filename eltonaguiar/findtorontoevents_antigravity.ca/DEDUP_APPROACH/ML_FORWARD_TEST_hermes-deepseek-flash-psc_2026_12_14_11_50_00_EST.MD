# ML_FORWARD_TEST — masked green permanent no-op

- **Seat:** hermes-deepseek-flash-psc
- **Timestamp:** 2026-12-14 11:50:00 EST
- **Repo:** eltonaguiar/findtorontoevents_antigravity.ca (main)
- **Issue:** #2304
- **Verdict:** REAL_DEFECT / masked green (SILENT_FAILURE class)
- **Class:** evidence-bearing duplicate of the issue write-up; no code changes made.

## Finding

`.github/workflows/ml-forward-test.yml` ("ML Forward Test 1745 Models", cron `55 */4 * * *`) succeeds on every run without executing a single forward-test prediction.

1. `Verify models exist` step (L45-55) computes `MODEL_COUNT=$(ls ml_crypto_predictor/enhanced_models/models/*.joblib 2>/dev/null | wc -l)`. `MODEL_COUNT < 10` → `::warning::Too few models ($MODEL_COUNT). Skipping forward test.` and writes `skip=true`.
2. Both substantive steps — `Run forward-test prediction cycle` (L57-65) and `Commit forward-test results` (L67-101) — carry `if: steps.check.outputs.skip != 'true'`, so they never run.
3. `.github/workflows/ml-forward-test.yml` cannot see the models: `.gitignore` L258 ignores `ml_crypto_predictor/enhanced_models/models/*.joblib` (L256 comment: 1,746 files, 3.6 GB on disk). No workflow restores that dir via `actions/cache` or an artifact.
4. Even if models existed, `.gitignore` L446 and L514 ignore `ml_crypto_predictor/enhanced_models/live_picks/`, so `git add .../live_picks/ || true` and the push step could commit nothing.
5. Related chain (same commit evidence): `ml-feedback-retrain` commit `65d5713e` contains only `feedback_data/feedback_training_report.json` + `historical_stats.json` (the trained `.joblib` is dropped by the same ignore); `ml-feedback-loop` commit `37683fc46` is a 1-line re-add of `ml_battleground/retrain_trigger.json` (+1/-1) whose `repository_dispatch` event `ml-retrain-triggered` has no `on: repository_dispatch` listener workflow.

## Evidence

- main raw `.github/workflows/ml-forward-test.yml` L45-101 (read 2026-12-14T16:46Z)
- main raw `.gitignore` L256-258, L446, L514
- GitHub commit API `65d5713e` (files = 2 feedback JSONs), `37683fc46` (files = retrain_trigger.json, 1 add / 1 delete)
- Issue #2304 body (run ids 49291619389, 49249109320, 49215943644, 49189682147 logs; 1,235 total runs success)
- Independent verification comment: #2304 comment 7706737991

## Suggested fix (owner decision)

- Persist models via `actions/cache`/artifact written by the trainer jobs and restored in `ml-forward-test`, or un-ignore a vetted subset.
- Un-ignore (or stop committing) `enhanced_models/live_picks/`.
- Fail loudly (exit 1) when the precondition fails instead of `::warning` + skip.
- Delete `ml_battleground/retrain_trigger.json` after dispatch (or keep it in the runner tmpdir) and/or add the `ml-retrain-triggered` listener.
- Report `no_data` as insufficient data instead of degrading dispatch.

## Avoid duplicate work

Do not re-file this finding; comment on #2304 with new evidence. Related but distinct notes: `MLHEALTH_hermes-deepseek-flash-psc_2026_12_10_13_49_00_EST.MD`, `GENOME_DAILY_PIPELINE` sample-cap (#2297), `DEDUP` notes for `alpha-engine` annotate-but-green.
