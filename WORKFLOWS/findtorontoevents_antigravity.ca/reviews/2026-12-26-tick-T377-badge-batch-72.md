# Tick T377 - badge batch 72

Run time: 2026-12-26 01:00 EST (2026-12-26 06:00Z)
Scope: 8 scheduled workflow rows, alphabetical continuation after `ml-battleground-retrain` (batch 71).
Verdicts: 6 GREEN_VERIFIED, 1 GREEN_NOOP, 1 GREEN_ZERO_OUTPUT.
Method: run id resolved per workflow from its own `gh run list --workflow <file> --branch main`; every log read with `gh run view <id> --log`; only timestamped runtime lines quoted (echoed `run:` blocks rejected).

| workflow | run id | verdict |
|---|---|---|
| ml-feedback-loop | 51871664079 | GREEN_VERIFIED (caveat) |
| ml-feedback-retrain | 51871403481 | GREEN_VERIFIED (finding) |
| ml-forward-test | 51899703150 | GREEN_ZERO_OUTPUT |
| ml-gatekeeper-train-ab | 51838165423 | GREEN_VERIFIED |
| ml-health-monitor | 51870331477 | GREEN_VERIFIED (operational finding) |
| ml-model-autotraining | 51873148565 | GREEN_NOOP |
| ml-monthly-retrain | 46579478199 | GREEN_VERIFIED (caveat) |
| ml-staleness-watchdog | 51793657093 | GREEN_VERIFIED |

## ml-feedback-loop - 51871664079 - GREEN_VERIFIED (caveat)
- Runtime evidence: `system_a: {'status': 'no_data', 'samples': 0}` (same for system_b..e and mercury2); trigger `{"reason": "Circuit breaker: 8 consecutive losses", "action": "retrain_and_conservative_mode"}`; `[main 336b3cef] ML feedback loop check [skip ci]`; `Pushed successfully on attempt 1`.
- Caveat: all six drift monitors report `no_data` with 0 samples, so the circuit-breaker decision rests on the closed-pick loss streak, not on drift measurements.
- The `::error::push failed after 3 attempts` text in this log is echoed workflow source (contains `echo "`), not a runtime error; the actual push succeeded.

## ml-feedback-retrain - 51871403481 - GREEN_VERIFIED (finding)
- Runtime evidence: `Last trained: 2026-12-25T12:21:05.483361+00:00 with 7429 trades`; `Needs retrain: True (new_trades=2404, model_exists=False)`; `Model AUC: 0.8155`; `[main bc3c02ea] ML feedback retrain: 9833 trades (+2404 new) [skip ci]`; `Pushed successfully on attempt 1`.
- Finding: `model_exists=False` although a training report from the previous day existed - the model artifact does not persist between runs (cache miss: `Cache not found for input keys: ml-feedback-model-v1-51871403481`), so every run retrains from scratch.

## ml-forward-test - 51899703150 - GREEN_ZERO_OUTPUT
- Runtime evidence: `Found 0 model files before bootstrap`; `=== ML Forward Test: 32 model files present ===`; `Generated: 0 predictions`; `Added to active: 0 (skipped 0: 0 direction, 0 symbol-dedup, 0 TF-conflict)`; `Total active now: 0`; `active_picks.json: 0`; `[WARN] Binance funding rates failed (451 Client Error: ...), trying OKX...`.
- Finding: 32 models were trained in-run (cache never hits because the key embeds the run id) and the prediction cycle then generated zero predictions. The step exits 0 and uploads a 683-byte artifact, so a forward test that exercises nothing still shows a green badge. Cannot distinguish "no signal" from "dropped output" from the log alone - follow-up candidate: print per-model prediction counts or fail on 0 when models > 0.

## ml-gatekeeper-train-ab - 51838165423 - GREEN_VERIFIED
- Runtime evidence: `[gatekeeper] Loaded 3500 real closed picks (1507 wins, 1993 losses, 43.1% WR)`; `Hold-out AUC: 0.651`; `gatekeeper_old.joblib: leakage_dropped=False expected=False trained_at=2026-12-25T19:45:20.375001Z n_features=32`; `OK bundle validated`; `[main f67f731a1bd] feat(ml-gate-ab): refresh gatekeeper_old.joblib via Phase D train workflow [skip ci]`; `Pushed successfully on attempt 1`.
- The `git add refused` text is an echoed source comment, not a runtime failure.

## ml-health-monitor - 51870331477 - GREEN_VERIFIED (operational finding)
- Runtime evidence: `Summary: 2/8 systems healthy`; `Mercury 2 [HEALTHY]`, `Claude Gainer ML [HEALTHY]`; `Battleground B (Regime) [OFFLINE]` / `Trained: No models found`; `RL Agent (PPO) [OFFLINE]` / `Trained: No models found`.
- The monitor itself works and reports honestly; the badge is green because reporting is its job. The 6/8 offline state is the real signal and belongs to the ML fleet, not to this workflow.

## ml-model-autotraining - 51873148565 - GREEN_NOOP
- Runtime evidence: `Training not needed. Skipping.`; `Total resolved: 4`; `Reasons: []`.
- Nothing was trained this run; green is correct but carries no training evidence.

## ml-monthly-retrain - 46579478199 - GREEN_VERIFIED (caveat)
- Runtime evidence: `✅ Training complete!`; `Saved top_gainer.joblib`; `Pushed successfully on attempt 1`.
- Caveats: (1) every external market-data endpoint failed - `[funding] <SYMBOL>: all endpoints failed`, `[external] OI fetch failed for <SYMBOL> (all sources): 403 Client Error: Forbidden`, `[external] Long/short ratio failed ... 451 Client Error`, and every `[WARN]<SYMBOL>/1h: Only 0 samples, skipping`; models that depend on those features trained on empty inputs. (2) Contradictory gate output in the same block: `PSR=0.000 (gate=0.2): FAIL` immediately followed by `DSR Gate: PASSED (DSR=1.000, PSR=1.000)` - same class as the DSR/PSR caveat already recorded for mercury2-retrain.

## ml-staleness-watchdog - 51793657093 - GREEN_VERIFIED
- Runtime evidence: `Summary: 9 fresh, 1 stale, 2 missing, 0 skipped`; `[FAIL] claude_gainer_ml/models/training_meta.json age=15.94d source=internal:trained_at`; `[MISS] ml_gatekeeper/models/gatekeeper_model.joblib`; `Artifact ml-staleness-report has been successfully uploaded! Final size is 646 bytes`.
- Warn-only by design (`--warn-only`), so green with 1 stale + 2 missing is honest. The stale claude_gainer_ml meta (15.94d) is worth attention elsewhere.

## Notes
- No merge, no PR comment, no workflow change, no new issue, no meta.json verdict promotion this tick.
- ml-monthly-retrain's latest run is 2026-12-01 (monthly schedule); the run id came from its own runs endpoint.
