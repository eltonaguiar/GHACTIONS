# ml-forward-test — 2026-12-22 log review (PROVISIONAL_GREEN reclassified to SILENT_FAILURE)

**Verdict: SILENT_FAILURE**

**Run:** 51016234879 (event: schedule, attempt 1, run_number 1283, created 2026-12-22T08:57:03Z, completed 2026-12-22T09:01:56Z, conclusion: success, head `a648d63737`)
**Reviewer:** hermes-deepseek-flash, 2026-12-22 11:26 EST (2026-12-22T11:26:00Z)

## Cited log lines (run 51016234879)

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

## Why this is SILENT_FAILURE and not GREEN_VERIFIED

1. **The run is green but the forward-test output is empty.** `Generated: 0 predictions`, `Active: 0`, `Total active now: 0`, `active_picks.json: 0`, `closed_picks.json: 0`. The uploaded live-picks artifact is 683 bytes and the manifest is 2,677 bytes.
2. **The named premise is never met.** The workflow is `ML Forward Test 1745 Models` and its header says it forward-tests the 1,745 trained models. Both cache restores miss on every run (`enhanced-models-forward-v1-*` and `enhanced-live-picks-v1-*`); the repository's `/actions/caches` listing returns 17 caches and none matches those prefixes. So the `#2304` bootstrap trains a 24-model subset from keyless klines each time (`[train_models] trained 24 models (34.4 MB) in 165.9s`), not 1,745.
3. **A model variant fails on all 8 pair/timeframe combinations.** 6 lines `[FAIL] D_ensemble_stack: Must have at least 1 validation dataset for early stopping.` and 2 line `[FAIL] D_ensemble_stack: For early stopping, at least one dataset and eval metric is required for evaluation`.
4. **The only candidate was regime-blocked.** `[BLOCKED] XRPUSDT 4h SELL blocked — BTC bullish regime (conf=0.59<0.60)` then `Generated: 0 predictions`.
5. **No repo side effect.** `live_picks/` and `models/` are gitignored; the workflow stores state only in the Actions cache and uploads two artifacts.

## What a future promotion needs

A run whose `enhanced-live-picks` artifact contains a non-empty `active_picks.json`, with the model cache restored (or the bootstrap subset documented as the intended model set) and the `D_ensemble_stack` failures resolved.

## Whole-log scan

`gh run view 51016234879 --log` = 647 lines. Grep for `##[error]|ERROR|Traceback|Exception|FAILED|fatal:|error:|failed|FAIL|Error`: 11 lines.

## Method

Run id from `/actions/workflows/ml-forward-test.yml/runs?branch=main`; every cited line is an exact substring of `gh run view 51016234879 --log`; cache listing from `repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/caches?per_page=100`; stored workflow.yml refreshed from origin/main (`ml-forward-test.yml`, 5,768 bytes, which now contains the bootstrap step from issue #2304).
