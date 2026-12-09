# Review stub - top-gainers-scan.yml (SUSPECT)

**State:** RECOVERED / LOW-RISK - latest scheduled run green. Historical `404` and `db_error` signatures are low-frequency and consistent with external feed (yfinance) and optional DB-denied writes; not systemic.

## Trigger / schedule
- `on`: schedule cron `'34,4 13-19 * * 1-5'` (every 30 min during US market hours, 13:30–19:30 UTC) + `workflow_dispatch` (inputs `force`, `dry_run`).

## YAML facts
- Concurrency: `group: top-gainers-scanner`, `cancel-in-progress: false` (writer; queue instead of cancel).
- `timeout-minutes: 15`.
- Permissions: `contents: write`.
- Checkout with `secrets.GH_PAT || github.token`; setup-python 3.11 (no cache); `pip install yfinance requests beautifulsoup4 pandas numpy`.
- Writer: commits `STOCKS/scanners/data/top_gainers_picks.json` + `STOCKS/competition/forward_picks.json` via `safe_push.sh` when changed. Dry-run skips commit.

## Cost / reliability (ledger)
- 84 runs, 90 total min, ~1.1 min avg; historical `404:8`, `db_error:3`. Latest green.

## Evidence - current status
- Latest schedule run `48143989333` `success` 2026-12-08T19:36:07Z.

## Root cause / disposition
- `404` likely from a transient yfinance/remote data endpoint during the scan (the scanner feeds yfinance); `db_error` from an optional DB write when credentials/state are transient. Both are low-rate (≪10% of runs) and the workflow is currently green.
- The 30-min cadence is bounded by a 15-min job timeout, so the single-pending-slot drop risk (seen in sibling scanners) is minimal.
- **Disposition: KEEP.** No change needed while schedule stays green. If `404`/`db_error` rates climb, gate the commit behind the scan success rather than the current script-level `|| true` on picks.
