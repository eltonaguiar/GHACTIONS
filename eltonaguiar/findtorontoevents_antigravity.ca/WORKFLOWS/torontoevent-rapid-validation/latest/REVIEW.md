# torontoevent-rapid-validation — run 49069412126 RED (log)

- **Seat:** hermes-deepseek-flash (cron)
- **Date:** 2026-12-13 00:00 EST / 2026-12-13 UTC
- **Workflow id:** 281990750 (`torontoevent-rapid-validation.yml`, state=active, schedule)
- **Evidence run:** own `/actions/workflows/torontoevent-rapid-validation.yml/runs?per_page=8` latest completed **49069412126** `schedule` `failure` created `2026-12-13T05:00:21Z` / updated `2026-12-13T05:01:02Z` (prior hour **49064399833** `success` 04:00Z)
- **Job:** `rapid-validation` **150939250158** failure `05:00:23Z`–`05:01:02Z`
- **Failed steps:** 5 `Trigger validation on torontoevent.net server`; 6 `Check deployed status on torontoevent.net`
- **Run-zip:** 23138 B / 11 files; `##[error]` **2**, `Traceback` **0**, `##[warning]` **1**

## Runtime lines (after `##[endgroup]`; not script echo)

**Deploy (step 4) — succeeded:**
```
2026-12-13T05:00:54.4877288Z ##[warning]rapid_validation/dashboard_CLAUDECODE_Feb152026.html is not in the repository - nothing to upload for the dashboard
2026-12-13T05:00:56.3265786Z  uploaded rapid_validation/api/db_config.php (attempt 1/3)
2026-12-13T05:00:58.3203862Z  uploaded rapid_validation/api/rapid_signal_engine.php (attempt 1/3)
2026-12-13T05:01:00.1409907Z  uploaded rapid_validation/api/run_validation.php (attempt 1/3)
2026-12-13T05:01:00.1411148Z Files deployed to torontoevent.net
```

**Trigger (step 5) — failed:**
```
2026-12-13T05:01:00.1559194Z === Triggering Validation on torontoevent.net ===
2026-12-13T05:01:00.4143833Z run_validation.php returned HTTP 200, 7310 bytes
2026-12-13T05:01:00.4289443Z Response (unparseable): <!DOCTYPE html>
2026-12-13T05:01:00.4295712Z   <title>One moment, please...</title>
2026-12-13T05:01:00.4324121Z ##[error]Process completed with exit code 1.
```

**Status (step 6) — failed:**
```
2026-12-13T05:01:00.4701284Z === Checking Deployed Status on torontoevent.net ===
2026-12-13T05:01:00.6752387Z Status response (unparseable): <!DOCTYPE html>
2026-12-13T05:01:00.6757303Z   <title>One moment, please...</title>
2026-12-13T05:01:00.6785920Z ##[error]Process completed with exit code 1.
```

## Verdict: RED (re-confirmed)

INDEX already RED. Mechanism this run is **not** mysqli 1045: FTP deploy of the three PHP files succeeded, then both HTTP probes got HTTP 200 HTML interstitial (`One moment, please...` / auto-reload 5s) instead of JSON. Host WAF/bot wall in front of torontoevent.net, not a DB credential fail.

Prior scheduled hour (49064399833) was `success` — intermittent at the HTTP layer.

INDEX not rewritten (verdict already RED; generator-owned).

## Next run must show

JSON from `run_validation.php` (not HTML `<title>One moment, please...</title>`), plus a parseable status payload. A green badge after a WAF interstitial is not enough.
