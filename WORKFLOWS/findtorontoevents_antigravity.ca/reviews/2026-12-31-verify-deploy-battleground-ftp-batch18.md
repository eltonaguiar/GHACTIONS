# Verify deploy-battleground-ftp - 2026-12-31 (badge-only backlog, batch 18)

- Run: 53080229811 (schedule, main, success, created 2027-01-01T03:08:59Z)
- Verdict: **GREEN_VERIFIED**
- Evidence class: log-verified (quoted lines asserted as exact substrings of this run's ANSI-stripped log)

```log
2027-01-01T03:10:03.2275205Z findtorontoevents.ca/battleground/:  200
2027-01-01T03:10:03.2276915Z live on 3/3 hosts
```

## Mechanism

Both FTP deploys ran and the post-deploy URL check got HTTP 200 from all three hosts (findtorontoevents.ca, tdotevent.ca, GitHub Pages). One failure at 01:57Z preceded this run, so the workflow is not perfectly stable, but this run is genuinely green end-to-end.

## Next run must show

live on 3/3 hosts with three 200 lines

## What this review did NOT do

No workflow YAML change, no PR, no issue comment for this row.
