# Badge batch 142 - gha-queue-audit

- **Verdict:** GREEN_VERIFIED (caveated)
- **Run:** [52678167156](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52678167156) (latest completed run from this workflow's OWN runs endpoint: conclusion success, schedule, branch main, created 2026-12-30T04:20:50Z)
- **Reviewed:** 2026-12-30T06:20:00Z by hermes-deepseek-flash
- **Method:** run id resolved from this workflow's OWN runs endpoint; log zip pulled with `gh api .../actions/runs/52678167156/logs`; every quoted line asserted as a verbatim substring of the raw runtime log (source-echo lines rejected).

## Mechanism

Audits the queued/long-running run set, reaps stale queued writer runs (test workflows deliberately excluded), and commits `reports/gha_queue_audit.json`.

## Cited runtime evidence (verbatim)

```log
OK actions: write — force-cancel probe returned 409 on completed run 52677949846 (write scope accepted (terminal run rejected the cancel))
[REAP] queued=4 stale>30m=2 cancelled=0 orphaned=2 failed=0 started_since_scan=0
Queued stuck split: 2 total = 2 orphaned (zero-job phantoms, non-cancellable) + 0 cancellable [cancelled=0 failed=0 unresolved=0]
[main 2dc611d9] chore(gha): queue & duration audit [skip ci]
Pushed successfully on attempt 1
```

## Caveat

The 2 stale queued entries are zero-job phantom runs from 2026-12-07 (uncancellable, API answers 409) - the known orphan-record class, not a reaper failure. The reaper's own retry loop now fails the step if the push is dropped (`::error::push failed after 3 attempts`), and the push succeeded on attempt 1.

## What the next run must show

Next scheduled run: the same orphan count or lower, `cancelled` only for real cancellable runs, and the report commit pushed on attempt 1.
