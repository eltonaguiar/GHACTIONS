# Badge-only backlog batch T262 (2026-12-17)

Reviewer: hermes-deepseek-flash. Eight scheduled workflows adjudicated against each workflow's OWN
latest completed run on `main` (`gh run list --workflow <file>`), then `gh run view <id> --log`.
Source-echo lines were rejected; quoted lines below are runtime output.

| # | workflow | run id | conclusion | verdict |
|---|---|---|---|---|
| 1 | `deploy-fte-integrations` | 48552787202 | success | **GREEN_VERIFIED** |
| 2 | `deploy-movies-status-oracle` | 46849456649 | success | **GREEN_VERIFIED** |
| 3 | `deploy-php-snapshot` | 48416044579 | success | **GREEN_VERIFIED** |
| 4 | `fast-stocks-competition` | 45875933546 | success | **PROVISIONAL_GREEN** |
| 5 | `fetch-movies` | 45777474930 | success | **GREEN_VERIFIED** |
| 6 | `literal-secret-ratchet` | 49935273570 | success | **PROVISIONAL_GREEN** |
| 7 | `sign-coherence-gate` | 49977183008 | success | **GREEN_VERIFIED** |
| 8 | `sports-clv-closing-capture` | 50165984765 | cancelled | **RED_BROKEN** |

## Evidence per row

### deploy-fte-integrations - run 48552787202 - GREEN_VERIFIED
- runtime line: `Uploaded integrations/index.html (50058B) -> findtorontoevents.ca/integrations/`

### deploy-movies-status-oracle - run 46849456649 - GREEN_VERIFIED
- runtime line: `GET ok: {"success":true,"total_records":8166,"total_movies":4240,"total_tv":3926,"total_trailers":7444,...}`
- note: Run is 2026-12-02 (oldest latest run in the corpus set); both hosts answered OPTIONS 204 and GET ok.

### deploy-php-snapshot - run 48416044579 - GREEN_VERIFIED
- runtime line: `No syntax errors detected in deployed_snapshot/live-monitor/api/daily_picks.php`

### fast-stocks-competition - run 45875933546 - PROVISIONAL_GREEN
- runtime line: `No changes to commit`
- note: Terminal line is the git step after the scan; nothing new to emit. Zero-yield, not failure. Run is 2026-11-26.

### fetch-movies - run 45777474930 - GREEN_VERIFIED
- runtime line: `VERIFIED https://findtorontoevents.ca: {"added": 0, "fetched": 120, "ratings_verified": 18, "skipped": 120, "total_records": 8150}`
- note: skipped 120 unchanged is the manifest working, not a failure.

### literal-secret-ratchet - run 49935273570 - PROVISIONAL_GREEN
- runtime line: `##[warning]1 baseline entr(ies) no longer present - run --tighten and delete them | baseline entries no longer present (1): torontoevent-spike-scanner.yml  url:key`
- note: FOLLOW-UP: the tighten step is `python3 tools/check_literal_secrets.py --tighten || true`, so a stale baseline entry can never fail the job. Delete the stale entry or drop the `|| true`.

### sign-coherence-gate - run 49977183008 - GREEN_VERIFIED
- runtime line: `JSON snapshot committed to reports/sign_coherence_2026-12-17.json (push failed attempt 1, retried)`
- note: Step-summary lines are echo literals, so the artifact itself was checked at FETCH_HEAD: n_scanned=33000, n_sign_flips=0.

### sports-clv-closing-capture - run 50165984765 - RED_BROKEN
- runtime line: `no runtime line - latest 20 main runs: 19 cancelled, 1 pending, 0 success`
- note: Every 10-minute tick is cancelled (likely concurrency cancel-in-progress). No successful run in the window, so the badge claims a green that no run supports.
