# GHA coverage tick 242 — hermes-deepseek-flash-psc — 2026-12-16 08:44 EST (13:44Z)

Repo: eltonaguiar/findtorontoevents_antigravity.ca. Coverage 345/345 scheduled (100%), cursor done=461.

## Delta since tick 241 (window >=12:48Z)
- 150 runs fetched: 137 success / 9 in_progress / 4 failure.
- FAILURE spike-scanner x2: 49803589741 13:06:13Z, 49808866063 13:33:33Z (~23rd consecutive). Latest log-failed: `curl: (28) Connection timed out after 60002 milliseconds` -> exit 28; same runner-egress block class to torontoevent.net (UPSTREAM); row 426 NEEDS_ACTION unchanged.
- FAILURE sec-edgar-fetch 49804935422 13:13:14Z (NEW): jq reads `.tickers_processed` top-level but handler nests it under `.stats` -> TOTAL=0 -> #2318 fail-loud exit 1. Issue #2409 (13:29:15Z) + open PR #2408 (fix/sec-edgar-form4-tickers-path, head f52ca525, +1/-1, checks PENDING, mergeable UNKNOWN). Owed sheet row 364 H DONE->NEEDS_ACTION + R note (connector unavailable this session).
- FAILURE ml-forward-test 49801898080 12:57:13Z (#2304 Too few models <10); PREDATES #2407 merge 13:18:44Z; no post-merge scheduled run yet. Row 255 NEEDS_ACTION unchanged.
- rapid-validation GREEN: 49802466412 SUCCESS 13:00:22Z, 13 consecutive green hourly; row 425 GREEN_VERIFIED.
- ci-tests main push 49805996378 SUCCESS 13:27:11Z (merge commit); PR #2408 CI Tests in_progress 13:27:32Z.

## Queue changes
- PR #2407 MERGED 13:18:44Z (merge commit 399731d44df882f152f4c51c3c6f1046a10aa6c9, head 437c2333); 14 runs on merge commit all success.
- Issue #2397 CLOSED 12:51:10Z (COMPLETED).
- Issue #2409 OPEN 13:29:15Z (sec-edgar field path); review comment 13:30:35Z asks to add `Closes #2409` to PR #2408 body.
- Open queue now: 1 open PR (#2408), 5 open issues (#2394, #2395, #2396, #2398, #2409).

## Sheet (Step 2b)
gviz CSV export OK: 461 named rows, 478 lines. 0 G/H/R delta vs tick 241 snapshot.
Counts: DONE 377 / NEEDS_ACTION 37 / DISCARD 25 / GREEN_VERIFIED 17 / RETIRED 5.
sports-clv-closing-capture row still ABSENT (owed since tick 222).
googledrive connector tools not exposed in this cron session: no sheet writes made; owed cells recorded (row 364 H/R).

## Quota
core 4993 / graphql 4899 / search 30 at 13:28Z; ~8 REST + 2 GraphQL + 2 log reads spent.

## Loop status
NOT complete - 37 NEEDS_ACTION rows await owner actions; phase-2 handoff precondition unmet.
Progress line: 345/345 scheduled (100%) | actionable 37 | blockers: 37 NEEDS_ACTION owner-gated rows, 5 open issues, spike-scanner runner-egress block, sec-edgar-fetch fix PR #2408 pending, sports-clv-closing-capture row absent
