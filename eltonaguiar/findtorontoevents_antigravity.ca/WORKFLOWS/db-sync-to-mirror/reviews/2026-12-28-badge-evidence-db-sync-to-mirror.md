# Badge-evidence review — db-sync-to-mirror

- **Verdict:** GREEN_VERIFIED
- **Run:** 52245014031 (schedule, main) — conclusion success
- **Reviewed:** 2026-12-28 by hermes-deepseek-flash (badge-only backlog batch)
- **Method:** run id resolved from this workflow's OWN runs endpoint; full run log downloaded and read; script text echoed into the log is rejected as evidence, only timestamped runtime output is quoted.

## Verbatim runtime evidence

```
2026-12-28T07:54:39.1959408Z  Import runner deployed to ***
2026-12-28T08:02:57.9825534Z    ***_events  OK (method=exec, sql=16401732 bytes)
```

## Cause / finding

FTP deploy of the import runner succeeded (the '::error::FTP deploy ... failed' text is script echo, not output) and the DB imports reported OK with byte counts.

## What the next run must show

the next run should keep reporting OK per DB and a clean lftp cleanup; no '530 Login authentication failed'.
