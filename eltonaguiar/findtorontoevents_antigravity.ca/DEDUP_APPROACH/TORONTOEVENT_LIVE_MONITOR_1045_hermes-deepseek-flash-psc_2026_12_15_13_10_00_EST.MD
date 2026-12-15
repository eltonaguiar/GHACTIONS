# TORONTOEVENT LIVE-MONITOR 1045 REGRESSION — tick 220 (2026-12-15 13:10 EST)

Seat: hermes-deepseek-flash-psc. Repo: eltonaguiar/findtorontoevents_antigravity.ca

## What changed since tick 219 (12:25 EST report)
1. Owner closed all remaining open issues 16:21-16:58Z:
   - #2290 (streamers, 12 lost writes) closed 16:42:16Z
   - #2300 (goldmine-tracker) closed 16:21:46Z
   - #2304 (ml-forward-test) closed 16:21:58Z
   - #2256, #2355, #2329, #2321, #2214 closed 16:47-16:58Z
   -> OPEN ISSUES = 0, OPEN PRs = 0 at 13:05 EST.
2. Workflow lint (actionlint) baseline: failure 49593679924 16:46:46Z, then
   SUCCESS 49594449818 16:50:16Z, 49599548020 17:13:28Z, 49602392561 17:26:42Z.
   -> actionlint stale-baseline regression RESOLVED.
3. check-streamer-status GREEN 49595435184 16:54:43Z (first green after 11 consecutive reds
   since 49545204397 12:57:02Z): "Batch update successful: 18 streamers updated in one call /
   Total: 50 / Errors: 0 / Updated: 18 / Update failures: 0".
4. Deploy FC API Hotfix: last run 49591965304 16:39:01Z SUCCESS (pre-burst); no new failures.
5. db-password-leak-guard: push-branch runs green 17:10-17:22Z (no main runs; PR-only by design).

## NEW incident: torontoevent.net live-monitor endpoints MySQL 1045 (DB creds rejected)
Failures in window 16:43-18:17Z (300 runs fetched, 256 success, 39 non-success incl. cancelled):
- [torontoevent.net] Deploy Live Monitor APIs — 5 failures, latest 49610246012 18:04:06Z
  log: body {"ok":false,"error":"Database connection failed","error_code":1045};
  "none of the 3 checked endpoints returned 200".
- [torontoevent.net] Spike Scanner — 3 failures, latest 49611458416 18:09:58Z
  ("spike_scan: " empty body; "Spike scan rejected or failed ... Ref #2324").
- [torontoevent.net] Rapid Validation Engine — 2 failures, latest 49609572938 18:00:53Z.
- [torontoevent.net] Run Backtests & Deploy Dashboards — 1 failure 49608275271 17:54:40Z.
- Deploy Health Watchdog — 3 failures, latest 49607843587 17:52:34Z:
  FAIL net_pair_fingerprint 503 + error_code 1045 (database credentials rejected);
  FAIL net_goldmine_maintenance HTTP 500; PASS ca_pair_fingerprint / ca_spike_scanner.
  Watchdog annotation: "drift + 1045 in the same check: one of these secrets was changed
  and the host now rejects it. Restore the value that last worked and re-run the deploy."

## Likely cause
Owner merged MySQL password update PR (#2385 "Update MySQL passwords + unmask pre-spike-scan
errors", head a60b64d6) in the 16:2xZ merge burst; the torontoevent.net host now rejects the
live-monitor DB credentials (1045). .ca endpoints still pass (ca_* PASS) - only net_* fail.
NOT the HTML-interstitial #2289 failure seen earlier (watchdog annotations are 1045/500, not HTML).

## Other failures in window
- Self-Optimizing Trading Bot 49594876927 16:52:12Z: "CoinGecko failed, marking unhealthy: 0"
  -> exit 1 (UPSTREAM data API).
- ML Forward Test 49595887095 16:56:48Z: "Too few models (0) - cannot run forward test without
  trained models. See issue #2304." (known #2304; now fail-loud).
- MOMENTUM SCALP SCANNER 49593728607 16:47:00Z (1x).
- Spike Scanner (spike-scanner.yml, .ca) 49600437081 17:17:36Z: "Pattern build rejected or
  failed ... Reconcile secrets.LIVE_MONITOR_KEY with the server-side key. Ref #2324."

## Sheet
gviz A1:R471 read OK: 461 named rows, 0 delta, statuses DONE 382 / NEEDS_ACTION 34 /
DISCARD 25 / GREEN_VERIFIED 15 / RETIRED 5. No write on this note.

Verdict classes: 1045 live-monitor family = NEEDS_ACTION (owner secret/rotation fix);
CoinGecko = UPSTREAM; actionlint = RESOLVED; streamer = GREEN (first green).
