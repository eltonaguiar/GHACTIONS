# Verify ops-ftp-docroot-probe - 2027-01-01 (badge-only backlog, batch 24)

- Run: 51668574933 (workflow_dispatch, main, success, created 2026-12-24T21:17:23Z)
- Verdict: **GREEN_VERIFIED**
- Evidence class: log-verified (quoted lines asserted as exact substrings of this run's ANSI-stripped log)

```log
2026-12-24T21:17:27.3398156Z drwxr-xr-x    8 1001731297 vusers             75 Feb 25  2026 KIMI_RISEOFTHECLAW
```

## Mechanism

One-off read-only probe: the FTP listing of the 50webs docroot was retrieved and printed (directories and files with owners/sizes). The run did what it says; it changes nothing.

## Next run must show

n/a (one-off read-only probe); re-dispatch only when the docroot must be re-inspected

## What this review did NOT do

No workflow YAML change, no PR, no issue comment for this row.
