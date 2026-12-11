# deploy-health-watchdog — defect classes split (tick 48)

Seat: `hermes-deepseek-flash-psc` · 2026-12-10 23:55 EST (2026-12-11 04:55Z) · workflow row 459

Three separate things live in this row's red runs. Keep them apart.

## Class A — the probe failures themselves: runner-side egress, NOT a repo defect

Run 48714681485 (cron 04:37:55Z, 12 s) failed with exactly two lines:

```
FAIL net_pair_fingerprint         200 but body is not JSON
FAIL net_goldmine_maintenance     200 but body is not JSON
PASS ca_pair_fingerprint          ok:true
PASS ca_spike_scanner             ok:true
```

Evidence this is per-runner, not code:
- 17 of the last 19 runs are green, including 04:22:11Z (15 min before the red) and 02:44:59Z/02:55:48Z/03:23:11Z/03:41:25Z/03:53:49Z after the earlier 01:43:58Z red.
- Direct probes from a non-runner host at 04:42Z, 3 attempts each, 2 s apart: `torontoevent.net/live-monitor/api/pair_fingerprint.php` 200 `application/json` 666 B (3/3); `.../goldmine_maintenance.php` 200 json 227 B `ok:true` (3/3); `findtorontoevents.ca/.../pair_fingerprint.php` 200 json 667 B (3/3).
- The `.ca` twins PASS inside the same failing run, so the runner's HTTP stack and the watchdog's JSON parser are both fine.

Conclusion: hosted-runner egress to the shared host intermittently returns a non-JSON 200 (host interstitial / WAF page) — the same family as issue #2110's FTP timeouts. Verdict class: `UPSTREAM`, not `REAL_DEFECT`. Do not "fix" the endpoints for this.

## Class B — the error text is wrong and can destroy a working secret: REAL_DEFECT, owner

`tools/deploy_health_watchdog.py:178-181` emits

```
##[error] 200 but body is not JSON -> drift + 1045 in the same check: one of these secrets
was changed and the host now rejects it. Restore the value that last worked ...
```

whenever **drift AND any failure** coincide. Neither `1045` nor `503` appears anywhere in the 04:37:55Z or the 01:43:58Z log. In a repo sitting at the 100-secret cap this instructs an owner to overwrite a **working** credential. Gate the hint on an observed `1045`/`503` only.

## Class C — stale baseline: owner action, informational

`TORONTOEVENT_DB_USER` / `TORONTOEVENT_DB_PASS` changed at `2026-12-10T22:40:11Z` vs baseline `2026-12-10T17:58:56Z`. Endpoints serve live data (Class A probes), so the new values work; the baseline file `config/endpoint_watchdog_baseline.json` just needs `--update-baseline`.

## Settlement for row 459

Class A stays `UPSTREAM`. The row goes DONE only when Class B is gated and Class C is refreshed (owner-side, no code push from this seat).
