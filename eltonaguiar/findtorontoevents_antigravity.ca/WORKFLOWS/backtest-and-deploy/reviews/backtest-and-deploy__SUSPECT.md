# Review stub - backtest-and-deploy.yml (SUSPECT)

**State:** RECOVERED - latest run green. Historical `404` (14) is consistent with the FTP verification/deploy steps hitting URLs/paths that are not yet live, not with a code failure.

## Trigger / schedule
- `on`: 3 schedules - `'54 6 * * *'` (daily 6:00 UTC), `'54 14,16,18,20 * * 1-5'` (weekday every 2h in US hours), `'54 */4 * * 0,6'` (weekend every 4h) + `push` (main, paths-scoped) + `workflow_dispatch`.

## YAML facts
- Concurrency: `group: auto-commit-main-${{ github.workflow }}`, `cancel-in-progress: false` (writer).
- `timeout-minutes: 60`.
- Job-level `permissions.contents: write`.
- `git rm --cached tmp/fte_clone` submodule fix; setup-python 3.11 (no cache); pip install yfinance/pandas/numpy/ccxt/requests/etc.
- Steps: Tier-1 backtest (`generate_dashboard_data.py`, only on daily cron or non-schedule), live scanner (`live_scanner.py`), commit results (safe_push retry x3, conflict-marker assert), FTP deploy (3 separate deploy scripts), verify deployments (curl 200 check), summary.

## Cost / reliability (ledger)
- 54 runs, 235 total min, ~4.4 min avg; historical `404:14`. Latest `success` (push, 48218992071, 2026-12-09T03:11:36Z).

## Evidence - current status
- Schedule `48267496343` `success` (2026-12-08T21:38:29Z). Other recent schedule runs green. The only `cancelled` was `48264878137` (2026-12-08T21:24:44Z) - superseded/queue cancellation, not a failure.

## Root cause / disposition
- `404` signature: the "Verify deployments" step curls `torontoevent.net/kimi-claw/`, `riseoftheclaw.html`, `updates/`, `live_competition.json` and prints status but does not gate on non-200 (the step prints status and continues). A 404 there is informational (path not deployed yet) and non-fatal.
- The workflow is a heavy writer (commit + 3 FTP deploys). Concurrency serialization is correct for the commit step, and `cancel-in-progress: false` is appropriate.
- **Disposition: KEEP.** Green. If `404` continues to appear in the verify step, either gate the verify on expected 200s for paths that must exist or drop the not-yet-live URLs to keep the step honest.
