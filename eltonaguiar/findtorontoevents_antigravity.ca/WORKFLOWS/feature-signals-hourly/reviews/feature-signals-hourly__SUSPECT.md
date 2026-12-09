# Review stub — feature-signals-hourly.yml

**Status:** SUSPECT — reviewed. **Verdict:** No schedule failure in last 100 schedule runs; healthy with one degraded sleeve in the latest log.

## YAML facts
- Triggers: `schedule` `26 0,8,16 * * *` (3x daily despite "hourly" name), `workflow_dispatch`.
- Job `emit`: `ubuntu-latest`, `timeout-minutes: 15`, Python 3.12. Permissions: `contents: write`.
- Concurrency: group `feature-signals-hourly`, `cancel-in-progress: false`. Cache: `pip` (setup-python `cache: 'pip'`). `continue-on-error`: 0.

## Evidence
- Last 10 schedule runs on `main` all `success`: 48262131434 (2026-12-09T08:34:30Z), 48198763577, 48106629431, 48020268642, 47956364084, 47867032260, 47781336906, 47724739317, 47673088948, 47628073445.
- Schedule scan `per_page=100`, non-success: 0 runs.
- Latest job 148158378427 (`emit`): conclusion `success`, but log carries a degraded sleeve (quoted):
  - `[WARN] premiumIndex from https://fapi1.binance.com failed: Expecting value: line 1 column 1 (char 0)`
  - `##[error]All premiumIndex endpoints failed (Binance fapi + Bybit)`
  - `##[warning]feature sleeve funding_rate_extreme failed: funding_rate_arb: all premiumIndex sources failed`
  - Then recovered in-run: `Wrote .../feature_signals_latest.json picks=19`, and after a push race (`[remote rejected] HEAD -> main (cannot lock ref ...)` / `error: failed to push some refs`), `Pushed successfully on attempt 2`.
- Ignored: push failure 48266063135 (2026-12-09T08:58:54Z) on `fix/ml-retrain-requirements-pin` — known 0-job conflict-marker phantom.

## Root cause / recovered
- premiumIndex sources returned empty/non-JSON, killing only the `funding_rate_extreme` sleeve; orchestrator continued and `safe_push.sh` recovered on attempt 2. Corpus `404:2` reflects endpoint log noise of this kind, not job failures.

## Disposition
- SUSPECT → healthy/recovered. No action; degraded-sleeve caveat only.
