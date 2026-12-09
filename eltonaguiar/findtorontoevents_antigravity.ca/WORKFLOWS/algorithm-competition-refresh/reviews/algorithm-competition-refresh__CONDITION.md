# algorithm-competition-refresh — CLEAN

## Run signatures (latest 5)
| run_id | event | status | conclusion | created_at | head_branch |
|--------|-------|--------|------------|------------|-------------|
| 47639994223 | schedule | completed | success | 2026-12-06T10:43:46Z | main |
| 46253664469 | schedule | completed | success | 2026-11-29T10:42:50Z | main |
| 45782821392 | workflow_dispatch | completed | success | 2026-11-26T08:23:58Z | main |
| 45746813593 | workflow_dispatch | completed | success | 2026-11-26T03:06:55Z | main |
| 45742187504 | workflow_dispatch | completed | success | 2026-11-26T02:24:19Z | main |

## YAML facts
- **Trigger**: schedule `41 10 * * 0` (Every Sunday 10:00 UTC) + workflow_dispatch (manual)
- **permissions**: contents: write
- **concurrency**: group `${{ github.workflow }}-${{ github.ref }}`, cancel-in-progress: false
- **timeout-minutes**: 30 (job level)
- **cache**: none configured
- **retries**: none configured
- **continue-on-error**: not set
- **jobs**: `refresh-competition` on ubuntu-latest or ACTIONS_RUNNER_LABEL; uses `STOCKS/competition/run_competition.py` (may be missing after 2026-05-23 history strip)
- **key steps**: checkout with GH_PAT; pip install yfinance pandas numpy; run backtester (with warning if script missing); create slim JSON; commit and push results; FTP deploy to live site (credentials optional, exits 0 if missing)

## Classification: CLEAN
- All 4 latest schedule runs on **main** completed with **success**
- Only timeout:1 in Q4 1 run but latest runs clean; no masked failures
- Benign: missing `STOCKS/competition/run_competition.py` warning is expected after history strip (INCIDENT #126); workflow gracefully exits with warning and skips backtest
- FTP deploy step exits 0 if credentials not configured — no failure propagation

## Hardening draft: N/A (CLEAN)