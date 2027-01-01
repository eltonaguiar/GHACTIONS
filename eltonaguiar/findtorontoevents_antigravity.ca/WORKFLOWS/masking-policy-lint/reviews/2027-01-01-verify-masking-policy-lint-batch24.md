# Verify masking-policy-lint - 2027-01-01 (badge-only backlog, batch 24)

- Run: 52688274966 (pull_request, fix/smart-picks-push-budget-20261230, success, created 2026-12-30T05:38:22Z)
- Verdict: **GREEN_VERIFIED**
- Evidence class: log-verified (quoted lines asserted as exact substrings of this run's ANSI-stripped log)

```log
2026-12-30T05:39:14.7943056Z [masking-lint] 64 workflows with continue-on-error; 10 silent (10 baselined, 0 NEW)
```

## Mechanism

The lint actually ran and measured: 64 workflows use continue-on-error, 10 are silent, all 10 baselined and 0 new, so --fail-on-new passed on a real count, not on an empty scan.

## Next run must show

0 NEW must stay 0 as workflows change; a new silent workflow should fail the job

## What this review did NOT do

No workflow YAML change, no PR, no issue comment for this row.
