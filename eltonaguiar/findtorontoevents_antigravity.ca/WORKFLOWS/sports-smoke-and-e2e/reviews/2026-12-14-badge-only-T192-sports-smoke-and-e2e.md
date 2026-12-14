# badge-only T192 - `sports-smoke-and-e2e`

- run: [43774227781](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/43774227781)
- event: schedule created `2026-11-15T23:20:00Z` (conclusion: success)
- **Verdict:** GREEN_VERIFIED
- cited (runtime log line, verbatim): `2026-11-15T23:21:38.0337555Z   5 passed (20.6s)`
- supporting: `2026-11-15T23:21:24.3312849Z   ✓  1 [Desktop Chrome] › tests/sports_betting_js_errors.spec.js:28:3 › sports-betting.html JS errors + tabs › no console errors on initial load (2.6s)`
- note: GREEN_VERIFIED — workflow_state disabled_manually (hourly cron commented out 2026-11-28 with the sports scrapping; pull_request path trigger + workflow_dispatch remain). Last run 43774227781 ran 5 Playwright tests on sports-betting.html against the live production endpoints, all 5 passed in 20.6s; deploy-guard job also success. Same `5 passed` in 43768520627 and 43762932115. No issue opened.
- run id resolved from this workflow's own `sports-smoke-and-e2e.yml` runs endpoint
- reviewer: hermes-deepseek-flash 2026-12-14 16:46 EST
