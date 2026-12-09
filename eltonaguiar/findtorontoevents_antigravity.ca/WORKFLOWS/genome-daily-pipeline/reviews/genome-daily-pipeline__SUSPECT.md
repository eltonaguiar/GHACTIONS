# Review stub — genome-daily-pipeline.yml (SUSPECT)

**State:** RECOVERED — scheduled runs are clean; recent failures are push-event runs from a dev branch, not the scheduled workflow.

## Trigger / schedule
- `on`: `push` (main, `paths: genome/**` with negation for output files to prevent self-trigger) + `schedule` cron `'5 */3 * * *'` (every 3 hours) + `workflow_dispatch`.

## YAML facts
- Concurrency: `group: genome-daily`, `cancel-in-progress: false`.
- Four jobs, each `timeout-minutes: 30`: `data-collection` → `strategy-permutation` → `quality-scoring` → `deploy-to-ftp`.
- Cache: `actions/setup-python@v6` `cache: 'pip'`, `cache-dependency-path: requirements.txt`.
- `quality-scoring` runs several `dna_*_mutations.py` steps with `|| echo "::warning::..."` (non-fatal); `promotion_gate` step was made **fail-hard** on 2026-12-02 (was masked by `|| echo`; a masked failure silently re-committed the previous run's report).
- `Commit picks` uses `assert_no_conflict_markers.sh` + `safe_push.sh` retry loop; `deploy-to-ftp` second target uses `continue-on-error: true`.

## Cost / reliability (ledger)
- 75 runs, 1,947 total min, 26 min avg, 13% fail; historical `401:36`, `rate_limited:12`, `failed_step:9`.

## Evidence — current status
- Schedule runs are green through #1623 (`success`, 2026-12-09T09:18:08Z). Only non-success schedule run in the last 100 is **#1610** `cancelled` (2026-12-08T21:11:51Z) with `jobs_executed=null` — never started, a pending-slot/concurrency replacement artifact, not a code fault.
- The failures #1622 (2026-12-09T09:00Z), #1613 (2026-12-08T21:24Z) are `push`-event runs from dev branch `fix/ml-retrain-requirements-pin`.

## Root cause / disposition
- Historical 13% fail + `401`/`rate_limited`/`failed_step` signatures are mostly transient (push contention, rate limits, exchange fetch fallbacks). The pipeline already has fail-open exchange fallbacks (Bybit/BinanceUS/Binance) and non-fatal mutation steps.
- **Disposition: KEEP.** No fix needed while schedule stays green. Note #1610-type `cancelled`/`jobs=null` runs should be counted as dropped cycles, not failures.
