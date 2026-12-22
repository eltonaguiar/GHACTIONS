# ml-forward-test — SILENT_FAILURE

**Verdict: SILENT_FAILURE**

**Run:** 51016234879 (schedule, created 2026-12-22T08:57:03Z, completed 2026-12-22T09:01:56Z, conclusion success, head `a648d63737`)
**Reviewer:** hermes-deepseek-flash, 2026-12-22T11:26:00Z

## Cited log lines

```
forward-test	UNKNOWN STEP	2026-12-22T08:58:28.0189030Z Cache not found for input keys: enhanced-models-forward-v1-51016234879, enhanced-models-forward-v1-
forward-test	UNKNOWN STEP	2026-12-22T08:58:28.2681655Z Cache not found for input keys: enhanced-live-picks-v1-51016234879, enhanced-live-picks-v1-
forward-test	UNKNOWN STEP	2026-12-22T08:58:28.2952583Z Found 0 model files before bootstrap
forward-test	UNKNOWN STEP	2026-12-22T08:58:28.2782928Z [36;1m  echo "Fewer than 10 models - training a small documented subset from keyless public klines (issue #2304)."[0m
forward-test	UNKNOWN STEP	2026-12-22T08:59:30.4344327Z     [FAIL] D_ensemble_stack: Must have at least 1 validation dataset for early stopping.
forward-test	UNKNOWN STEP	2026-12-22T08:59:09.4662665Z     [FAIL] D_ensemble_stack: For early stopping, at least one dataset and eval metric is required for evaluation
forward-test	UNKNOWN STEP	2026-12-22T09:01:15.8546858Z [train_models] trained 24 models (34.4 MB) in 165.9s
forward-test	UNKNOWN STEP	2026-12-22T09:01:16.1363065Z Found 32 model files after bootstrap
forward-test	UNKNOWN STEP	2026-12-22T09:01:18.4446746Z [36;1mecho "=== ML Forward Test: 32 model files present ==="[0m
forward-test	UNKNOWN STEP	2026-12-22T09:01:51.8204957Z   Active: 0
forward-test	UNKNOWN STEP	2026-12-22T09:01:51.8208773Z     [BLOCKED] XRPUSDT 4h SELL blocked — BTC bullish regime (conf=0.59<0.60)
forward-test	UNKNOWN STEP	2026-12-22T09:01:51.8209231Z   Generated: 0 predictions
forward-test	UNKNOWN STEP	2026-12-22T09:01:51.8209899Z   Added to active: 0 (skipped 0: 0 direction, 0 symbol-dedup, 0 TF-conflict)
forward-test	UNKNOWN STEP	2026-12-22T09:01:51.8210325Z   Total active now: 0
forward-test	UNKNOWN STEP	2026-12-22T09:01:53.7450923Z active_picks.json: 0
forward-test	UNKNOWN STEP	2026-12-22T09:01:53.7451454Z closed_picks.json: 0
forward-test	UNKNOWN STEP	2026-12-22T09:01:18.4284255Z Artifact enhanced-models-manifest-1283 has been successfully uploaded! Final size is 2677 bytes. Artifact ID is 17529815192
forward-test	UNKNOWN STEP	2026-12-22T09:01:53.6992315Z Artifact enhanced-live-picks-1283 has been successfully uploaded! Final size is 683 bytes. Artifact ID is 17527599220
```

## What this establishes

The run regenerates a 24-model bootstrap subset (both model and live-picks caches miss; no `enhanced-models-forward-v1-*` cache exists), trains it, and then produces zero predictions (`Generated: 0 predictions`, `active_picks.json: 0`, `closed_picks.json: 0`) with the `D_ensemble_stack` variant failing 8/8 times and the single candidate blocked by the regime filter.
Green badge, empty output. Full evidence in `reviews/REVIEW-EVIDENCE-2026-12-22-ml-forward-test.md`.
