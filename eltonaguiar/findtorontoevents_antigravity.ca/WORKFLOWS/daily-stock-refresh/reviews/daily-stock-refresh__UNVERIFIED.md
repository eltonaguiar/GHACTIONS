# daily-stock-refresh.yml — UNVERIFIED review (RETIRED)
Repo: eltonaguiar/findtorontoevents_antigravity.ca · Verified 2026-12-09 via `runs?per_page=3` (total 285 runs).
Local file: `.github/workflows/daily-stock-refresh.yml.disabled` (retired 2026-12-08).

## Recent runs (per_page=3, all pre-retirement)
- 47937025832 schedule success main 2026-12-07T22:43:12Z
- 47845554407 schedule success main 2026-12-07T14:44:50Z
- 47440600747 schedule success main 2026-12-04T22:42:56Z
- No failures in top 3; these Dec 7 successes pre-date the 2026-12-08 retirement and must not be read as current health.

## Evidence (header comment, lines 1-24 of .disabled file)
- Legacy `findstocks/api/` PHP endpoints all HTTP 404 and never existed in repo (`git log -- findstocks/api` on main empty): import_picks.php, fetch_prices.php, daily_refresh.php, get_report.php; report page /findstocks/portfolio/report.html also 404.
- Old crons ran twice/weekday, downgraded every failure to `::warning::` / `continue-on-error: true`, reported success while writing nothing.
- Replacements exist: `daily-prices-yf-refresh.yml` (daily_prices) + `stock-picks-writer.yml` (stock_picks from stocksunify2 ledger). `tools/gha_dead_endpoint_guard.py` blocks reactivation against the dead surface. Revive only via `git revert` after endpoints return 200 with real payloads and steps fail loud.

## YAML facts (grep, .disabled file)
- Crons `'41 22 * * 1-5'` and `'41 14 * * 1-5'`; concurrency cancel-in-progress: true; timeout-minutes: 20.
- Multiple `continue-on-error: true` steps (lines 139, 207, 224) — the silent-green mechanism.

## Disposition / draft fix
- **DELETE from active inventory / keep retired (.yml.disabled). No fix, no revival** unless the findstocks/api backend is rebuilt. Coverage now via the two replacement workflows above.
