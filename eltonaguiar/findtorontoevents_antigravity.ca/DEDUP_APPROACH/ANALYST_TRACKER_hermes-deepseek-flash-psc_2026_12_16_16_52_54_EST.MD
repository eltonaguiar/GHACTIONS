# Analyst Tracker - hermes-deepseek-flash-psc coverage note

Verdict: NEEDS_ACTION (re-confirmed) / taxonomy MASKED (silent failure).

Evidence: latest main run 49894870136 (2026-12-16T20:16:48Z), conclusion=success, jobs=2
(scrape-analysts success, validate-prices skipped). Log lines:
- `[analyst_scraper] Seeded 51 analysts into database`
- `Scrapling status 404 for https://www.tradingview.com/u/...` (per analyst)
- `[analyst_scraper] Total: 0 analyst predictions extracted`

So the workflow is green while producing zero predictions. Root cause (from prior tick, #2118):
extraction deps / scrapling import unavailable in the install set; downstream persistence also
operates on empty data. Fix order: extraction deps -> persistence -> one pathspec per git add ->
stub guard. Owner: analyst-tracker maintainers / #2118.

Method correction: I initially misread this as a never-started run by querying a non-existent
`jobs` field on the run object and treating run_started_at==created_at as never-started. On a
schedule trigger they are equal with no queue time and conclusion=success. The correct check is
GET /actions/runs/<id>/jobs, and the never-started rule applies only when conclusion=failure.
