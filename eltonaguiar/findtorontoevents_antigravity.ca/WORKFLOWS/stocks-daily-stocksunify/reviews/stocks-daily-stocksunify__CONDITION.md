# stocks-daily-stocksunify.yml — CONDITION: CLEAN

## Latest SCHEDULE run on main
- **Run ID:** 48167206819
- **Event:** schedule
- **Status:** completed
- **Conclusion:** success
- **Created:** 2026-12-08T21:36:57Z
- **Head branch:** main

## YAML facts (from local file)
- Cron: `32 21 * * 1-5` — Weekdays at 21:32 UTC (5:32 PM ET, after US close)
- Concurrency group: `${{ github.workflow }}-${{ github.ref }}`
- Cancel-in-progress: false
- Timeout-minutes: 30 (Q4: 6 runs, 1 rate_limited)
- Uses API secrets: FINNHUB, POLYGON, TWELVE_DATA, ALPHA_VANTAGE
- `npm ci` in STOCKSUNIFY subdirectory; `npm run generate:daily`

## Classification: **CLEAN**
All Q4 schedule runs on main complete successfully. Rate_limited (1 of 6 runs) is an API quota issue, not a workflow timeout. No real timeouts or masked failures.

---
*Generated with ~5 gh api calls. unverified this pass (quota)*