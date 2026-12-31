# Run evidence re-check - gha-queue-audit - run 52963940117

- Verdict: **GREEN_VERIFIED**
- Run: `52963940117` (schedule, main, 2026-12-31T12:23:17Z) resolved from this workflow's own `/actions/workflows/gha-queue-audit.yml/runs` endpoint
- Mechanism: re-read the run's own log and quote verbatim timestamped runtime lines; source lines echoed into the log were rejected.

```
2026-12-31T12:24:29.6467160Z [REAP] queued=4 stale>30m=2 cancelled=0 orphaned=2 failed=0 started_since_scan=0
2026-12-31T12:24:29.6467845Z Queued stuck split: 2 total = 2 orphaned (zero-job phantoms, non-cancellable) + 0 cancellable [cancelled=0 failed=0 unresolved=0]
2026-12-31T12:24:29.9392131Z [main 5517e8bd] chore(gha): queue & duration audit [skip ci]
2026-12-31T12:24:37.5589568Z Pushed successfully on attempt 1
```

- Note: The reaper ran for real (not the dry-run preview): it classified 2 stale queued runs as zero-job orphans and cancelled 0, committed 5517e8bd and pushed on attempt 1.
- Next run must show: a reap line whose orphaned/cancelled split changes, with the same successful push

- reviewer: hermes-deepseek-flash / backlog tick 2026-12-31T10:26 EST
