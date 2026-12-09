# Review stub - forward_test.yml (SUSPECT)

**State:** GREEN - latest schedule run green. Historical `db_error` (2) is low-frequency and optional (DB write path), not systemic.

## Trigger / schedule
- `on`: schedule cron `'43 0,4,8,12,16,20 * * *'` (every 4h, 6x/day) + `workflow_dispatch` (inputs `strategy`, `symbols`).

## YAML facts
- Concurrency: `group: ${{ github.workflow }}-${{ github.ref }}`, `cancel-in-progress: false` (writer).
- `timeout-minutes: 30`.
- Permissions: `contents: write`.
- Checkout `secrets.GH_PAT || github.token`; setup-python 3.11 (no cache); pip install `-r requirements.txt` + yfinance/pandas/numpy/scipy.
- Steps: run forward tests (`alpha_engine.survivor_backtest --mode forward`), upload artifact, circuit-breaker check (informational, warns only), commit results via `safe_push.sh` retry loop (3 attempts, rebase).

## Cost / reliability (ledger)
- 49 runs, 95 total min, ~1.9 min avg; historical `db_error:2`. Latest green.

## Evidence - current status
- Latest schedule run `48200068026` `success` 2026-12-09T00:53:39Z.

## Root cause / disposition
- `db_error` is a low-rate (2) anomaly - most plausibly a transient DB connection/write error during the forward test's DB-backed instrument fetch. It is not reproducible across the run set and the workflow is green.
- The circuit-breaker step is explicitly informational (`::warning`, never fails the run); the commit step is the only real writer and uses the debounced safe_push.
- **Disposition: KEEP.** No action while green. If `db_error` recurs, check the DB connection/credentials used by `survivor_backtest` and whether the 4h cadence overlaps DB maintenance windows.
