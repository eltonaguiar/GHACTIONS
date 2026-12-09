# Review stub — qa-market-validation.yml (SUSPECT)

**State:** MIXED / mostly recovered. Two distinct failure modes observed: (1) the validation gate correctly going red on a real CRITICAL flag (working as intended), and (2) the artifact commit/push step exhausting its 300s budget on a storm-commit repo (infra contention, not a validation defect). Recent schedule runs are largely green.

## Trigger / schedule
- `on`: `schedule` cron `'13 * * * *'` (hourly) + `push` (main, paths: `tools/qa_ledger.py`, `audit_dashboard/data/picks_now_live_pnl.json`, workflow file) + `workflow_dispatch`.

## YAML facts
- Concurrency: `group: ${{ github.workflow }}-${{ github.ref }}`, `cancel-in-progress: false`; the file explicitly documents `queue: single` acceptance (a newer trigger replaces a pending run; output superseded).
- Job `qa-validation`: `runs-on: ubuntu-latest`, `timeout-minutes: 30`, `if:` skip on `[skip ci]` pushes.
- Cache: `actions/setup-python@v6` `cache: 'pip'`.
- Steps: adopt freshest published snapshot from `origin/main` (fixes STALE_SNAPSHOT race) → `python tools/qa_ledger.py` (fails on any CRITICAL flag) → commit artifact via `safe_commit_push.sh` with `MAX_TOTAL_SECONDS=300`, `SAFE_COMMIT_INITIAL_JITTER_MAX=15`, `GIT_NET_TIMEOUT=90`.
- Env includes exhaustive quote-provider keys (FINNHUB/TIINGO/TWELVE_DATA/ALPHA_VANTAGE/FMP) to avoid the `ALL 7 sources failed` failure mode.

## Cost / reliability (ledger)
- 222 runs, 2,177 total min, 9.8 min avg, 11% fail; historical `timeout:28`, `failed_step:4`.

## Evidence — failure modes
1. **Push-budget exhaustion** (most recent schedule failure):
   - Run **#605** (id 48195782852), `failure`, 2026-12-09T00:24:48Z: validation step passed ("QA ledger: 182 picks from a snapshot 63 min old … 0 flags (0 critical)"), then:
     ```
     ##[error]Commit/push budget 300s exhausted before backoff; aborting
     ##[error]Process completed with exit code 1.
     ```
   - Run **#599** (id 48163611000), `failure`, 2026-12-08T21:18:07Z: same signature — `error: failed to push some refs …`, attempts exhausted budget (`backing off … budget_left=142s …` → `budget 300s exhausted`).
   - Cause: write contention on the storm-commit repo — rebase/push keeps failing/timing out and consumes the 300s budget before the artifact lands. Not a validation defect.
2. **Genuine validation gate red**:
   - Run **#566** (id 47829497948), `failure`, 2026-12-07T13:20:30Z: `QA ledger: 183 picks from a snapshot 25 min old (limit 90 min), 1 flags (1 critical)` → exit code 1. The gate correctly blocked an unvalidated/flagged snapshot.

## Current status
- Latest schedule **#615** `success` 2026-12-09T09:13:49Z; schedule runs #606–#615 are mostly green. Recent failures are `push`-event runs from dev branch.

## Disposition: **KEEP** (with one draft improvement)
- Validation gate is doing its job — keep fail-hard. 
- Draft fix for the recurring infra failure: the *commit/push* of the artifact is not part of the validation verdict. When the gate passes but the push exhausts `MAX_TOTAL_SECONDS` (300s), downgrade to a `::warning` and exit 0 (artifact self-heals next hour; the dashboard panel records the last committed state). Keep the gate's fail-hard exit for validation flags only.
