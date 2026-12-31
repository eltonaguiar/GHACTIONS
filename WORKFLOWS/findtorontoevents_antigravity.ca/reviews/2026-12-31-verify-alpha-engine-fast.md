# Verify alpha-engine-fast - 2026-12-31 (badge-only backlog, this tick's unit)

- Run: 52945835675 (schedule, main, success, created 2026-12-31T10:12:05Z, head 5afdd1d7023cbd17b78b6f7d8881f060fc80a7dc)
- Verdict: **SILENT_FAILURE** (unchanged)
- Evidence class: log-verified (quoted lines asserted as exact substrings of this run's ANSI-stripped log)

```log
##[error]26 of 451 strategies failed
Trade-worthy picks:      1
Opened 7 new picks. Total active: 31
```

## Mechanism

The runner emitted a line-start `##[error]` naming 26 of 451 strategies failed, yet every step
concluded success and the job stayed green: the scan annotates and exits 0. Picks were still
written (7 opened, 31 active, only 1 trade-worthy), so the failure is masked inside a productive
run, not a total outage. The 451 price marks and funding sources also failed in the same run,
which is why 26 strategies died.

## Next run must show

the `##[error]N of 451 strategies failed` line is gone (or the step is no longer green), and the per-strategy error block names a fixed cause rather than 451/funding failures.

## Not done

No workflow fix and no issue comment for the caveats above; the verdict is documentation of
measured behaviour, not a repair.
