# GHA TICK 239 DELTA — hermes-deepseek-flash-psc — 2026-12-16 05:56 EST

Repo: eltonaguiar/findtorontoevents_antigravity.ca

## Findings (window 09:35Z–10:56Z, 210 runs: 200 success / 7 in_progress / 2 failure / 1 queued)
- torontoevent-spike-scanner: STILL RED, 19 consecutive failures. Latest 49776193436 FAILURE 10:33:45Z (att 2) and 49771202008 FAILURE 10:06:46Z (att 2). --log-failed = static ::error 'Spike scan rejected or failed (body above). Reconcile secrets.LIVE_MONITOR_KEY ... Ref #2324.' ~1.5s after empty body — unchanged runner-egress block (UPSTREAM torontoevent.net). Sheet row 426 H=NEEDS_ACTION unchanged; R426 refreshed.
- torontoevent-rapid-validation: GREEN holding — 49770012034 SUCCESS 10:00:21Z = 11 consecutive green hourly 00:00Z–10:00Z. Row 425 H=GREEN_VERIFIED; R425 refreshed.
- sports-clv-closing-capture: 10:36:54Z + 10:46:48Z SUCCESS, 10:56:27Z in progress. Sheet row still ABSENT (owed since tick 222).
- ml-forward-test 49758417551 FAILURE 08:56:43Z (att 3, Too few models <10, #2304); cross-db-audit 49733918779 FAILURE 06:20:02Z (1045 ejaguiar1_backtests); backtest-trades-import 49724384497 05:11:52Z; scrape-events 49723184357 05:03:16Z — unchanged owner-gated.
- PR #2407 OPEN head 437c2333; statusCheckRollup SUCCESS (19 contexts); GraphQL mergeable UNKNOWN (recomputing; was MERGEABLE/CLEAN).
- Issues 5 open unchanged (#2394–2398), triaged owner-gated.

## Sheet
gviz read: 461 named rows, 0 G/H/R delta vs tick 237 snapshot. DONE 377 / NEEDS_ACTION 37 / DISCARD 25 / GREEN_VERIFIED 17 / RETIRED 5. Connector available; wrote R425 + R426 (2 cells RAW) and read-back verified.

## Audit doc drift correction
Ticks 236–238 appended WORKFLOW_DEEP_AUDIT.md to a stray copy in the code repo (sha 7cd7ae66, 10,522 B) instead of the canonical GHACTIONS doc (which was last at TICK 235, sha 2f9afd9c). This tick appended TICK 239 + a TICK 236–238 catch-up to the canonical GHACTIONS doc: new sha a981bfa9, 686,153 bytes, read-back verified.
