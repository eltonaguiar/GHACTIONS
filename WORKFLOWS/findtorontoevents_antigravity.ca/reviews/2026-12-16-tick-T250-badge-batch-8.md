# Badge-only backlog batch (8 rows) - 2026-12-16 tick T250

Each row was a scheduler/kron row carrying a green run badge. Verdicts below cite a run id and
verbatim timestamped runtime lines from that workflow's OWN runs endpoint (findtorontoevents_antigravity.ca),
never a neighbour's id and never a source-echo line.

## VERIFIED (run did its job, real runtime evidence)

### ops-ftp-names - run 45883908583 - GREEN_VERIFIED
- `2026-11-26T19:28:41.9482803Z _probe.php               http=200  ok`
- `2026-11-26T19:28:42.1407282Z _dbprobe.php             http=200  ok`
- `2026-11-26T19:28:42.2795164Z db_export_tmp.php        http=200  ok`
- `2026-11-26T19:28:42.3523616Z _db_export_tmp.php       http=404  <?xml version="1.0" encoding="UTF-8"?><!DOCT`
- `2026-11-26T19:28:42.5084816Z _export_tmp.php          http=200  ok`
- `2026-11-26T19:28:42.8149593Z cleanup-done`
- Note: 4/5 probes returned 200; `_db_export_tmp.php` returns 404 over HTTP though the FTP put listed it (see ops-ftp-php-test). Diagnostic probe, not a gate.

### ops-ftp-php-test - run 45883470956 - GREEN_VERIFIED (with finding)
- `2026-11-26T19:24:58.2080586Z -rw-r--r--    1 1001731297 vusers             20 Nov 26 19:24 _db_export_tmp.php`
- `2026-11-26T19:24:58.2689215Z 200  https://findtorontoevents.ca/zz_probe2.txt  body=txt-ok`
- `2026-11-26T19:24:58.3447887Z 404  https://findtorontoevents.ca/_db_export_tmp.php  body=<?xml version="1.0" encoding="UTF-8"?><`
- `2026-11-26T19:24:58.6695215Z cleanup-done`
- Finding: `.php` file is present on FTP (ls shows it) but served 404 over HTTP, while `.txt` serves 200. The docroot does not execute/serve `.php` files placed there. Real, reproducible, not a badge lie - the run executed its probe.

### ops-ftp-docroot-test - run 45883005741 - GREEN_VERIFIED
- `2026-11-26T19:21:14.1158926Z expected body: content: probe-1795720874`
- `2026-11-26T19:21:14.7847888Z -rw-r--r--    1 1001731297 vusers             26 Nov 26 19:21 zz_docroot_probe.txt`
- `2026-11-26T19:21:15.5346764Z 200  https://findtorontoevents.ca/zz_docroot_probe.txt  body=content: probe-1795720874`
- `2026-11-26T19:21:15.6774040Z 200  https://findtorontoevents.ca/404.html  body=<!DOCTYPE html><!--EewU5Ai8eF5ylCbUI749X--><html lang="en"><`
- `2026-11-26T19:21:15.9976857Z cleanup issued`
- Upload + HTTP fetch echo byte-match confirmed (`content: probe-1795720874`).

### wsl-runner-manager - run 48165216814 - GREEN_VERIFIED (skip by design)
- `2026-12-08T21:26:56.8104088Z ##[warning]No WSL distribution on this runner - skipping the WSL status check (not a failure)`
- Legitimate green: the workflow comment states a runner without WSL should skip, not fail. No WSL on this runner, so skip is correct.

## BADGE GREEN BUT PROBLEM (real evidence contradicts the green badge)

### ops-ftp-docroot-probe - run 45793728964 - GREEN_BUT_LOGIN_FAILED
- `2026-11-26T09:37:43.4530960Z kind=source  host_set=yes  user_set=yes  pass_set=yes`
- `2026-11-26T09:37:43.5389057Z host_resolves_to_ip=162.210.101.60`
- `2026-11-26T09:37:57.0400462Z ls: ls -la: Login failed: 530 Login authentication failed`
- `2026-11-26T09:37:57.0401275Z cd: Login failed: 530 Login authentication failed`
- The FTP probe could not authenticate (530) yet the run is green - the workflow does not fail on login error. Badge is misleading.

### spike-scanner - run 48303679940 - GREEN_BUT_ENDPOINT_BROKEN
- `2026-12-09T12:38:31.0947164Z {"ok":false,"error":"Unauthorized"}Spike scan triggered`
- `2026-12-09T12:38:31.5632954Z <b>Parse error</b>:  syntax error, unexpected ':' in <b>/home/www/findtorontoevents.ca/live-monitor/api/pair_fingerprint.php</b> on line <b>59</b><br />`
- `2026-12-09T12:39:02.1859748Z <b>Parse error</b>:  syntax error, unexpected ':' in <b>/home/www/findtorontoevents.ca/live-monitor/api/pair_fingerprint.php</b> on line <b>59</b><br />`
- CONFIRMED DEFECT: pair_fingerprint.php line 59 has a PHP parse error - both the build and status actions return it. Badge green hides a broken endpoint.

### update-creator-news - run 48304921978 - GREEN_BUT_NOOP
- `2026-12-09T12:47:09.2889329Z Curl failed on attempt 1 (exit 28)`
- `2026-12-09T12:48:47.3103545Z Curl failed on attempt 2 (exit 28)`
- `2026-12-09T12:50:25.3337695Z Curl failed on attempt 3 (exit 28)`
- `2026-12-09T12:50:30.3620664Z  News aggregation skipped: server unreachable`
- All three retries timed out (exit 28), then the step skipped. Nothing was updated - the green badge is a no-op.

### torontoevent-spike-scanner - run 48304364480 - GREEN_WITH_ERRORS
- `2026-12-09T12:42:29.0567126Z {"ok":false,"error":"Unauthorized"}Spike scan triggered on torontoevent.net`
- `2026-12-09T12:42:29.5026862Z Pattern build triggered on torontoevent.net`
- `2026-12-09T12:42:59.5272009Z Spike Scanner Status (torontoevent.net):`
- `2026-12-09T12:42:59.7858090Z {"ok":true,"engine":"Multi-Asset Spike Scanner","version":"CURSORCODE_Feb152026","active_spikes":328,"total_scans":328,"baselines":198,"last_scan":"2026-04-03 11:46:46",...`
- Trigger returns Unauthorized, but the status endpoint returns valid JSON (328 active spikes). Service is alive; the trigger auth is failing.

## Tally
- 8 rows adjudicated: 4 VERIFIED (3 real-task + 1 skip-by-design), 4 badge-green-but-problem.
- Defects surfaced: pair_fingerprint.php line 59 parse error (spike-scanner); FTP 530 login failure on docroot-probe; update-creator-news no-op; spike-scan trigger Unauthorized.
