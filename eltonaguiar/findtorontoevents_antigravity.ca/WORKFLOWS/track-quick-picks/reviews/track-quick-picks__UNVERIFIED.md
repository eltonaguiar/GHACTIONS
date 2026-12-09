# track-quick-picks.yml — UNVERIFIED review (RETIRED)
Repo: eltonaguiar/findtorontoevents_antigravity.ca · Verified 2026-12-09 via `runs?per_page=3` (total 173 runs).
Local file: `.github/workflows/track-quick-picks.yml.disabled` (retired 2026-12-08).

## Recent runs (per_page=3, all pre-retirement)
- 47949388418 schedule success main 2026-12-07T23:58:14Z
- 47652432017 schedule success main 2026-12-06T13:00:31Z
- 47450864533 schedule success main 2026-12-04T23:58:18Z
- No failures in top 3; these Dec 7 successes pre-date the 2026-12-08 retirement and are not current health.

## Evidence (header comment, lines 1-19 of .disabled file)
- Legacy `findstocks/api/` PHP endpoints all HTTP 404 and never existed in repo: tracked_portfolios.php, quick_picks.php; verified page /findstocks/portfolio/quick-picks.html also 404.
- Each step piped curl into `python3 -c` with a bare `except:`, swallowing 404 HTML as "not JSON", exiting 0 — green while touching nothing.
- No consumer lost: nothing reads tracked_portfolios (schema-only, 0 rows in 2026-05-15 dump) or the quick-pick cache; `tools/gha_dead_endpoint_guard.py` blocks reactivation. Revive only via `git revert` after endpoints return 200 and steps fail loud.

## YAML facts (grep, .disabled file)
- Crons `'57 23 * * 1-5'` and `'57 12 * * 0'`; concurrency cancel-in-progress: true; timeout-minutes: 10.
- No `cache:` / `continue-on-error:` lines (silence was via bare-except shell, not step config).

## Disposition / draft fix
- **DELETE from active inventory / keep retired (.yml.disabled). No fix, no revival** unless the findstocks/api backend is rebuilt.
