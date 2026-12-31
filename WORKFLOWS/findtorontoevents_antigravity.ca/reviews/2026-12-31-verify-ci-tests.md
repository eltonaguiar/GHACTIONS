# Verify ci-tests - 2026-12-31 (badge-only backlog, this tick's unit)

- Run: 52930854234 (schedule, main, success, created 2026-12-31T08:23:44Z, head b5abf0763ef01327c9b5f4728566b75598ac4532)
- Verdict: **GREEN_VERIFIED** (unchanged)
- Evidence class: log-verified (quoted lines asserted as exact substrings of this run's ANSI-stripped log)

```log
3346 passed, 16 skipped, 22 deselected, 1 xpassed, 4 warnings in 167.62s (0:02:47)
5559 passed, 486 skipped, 30 deselected, 12 warnings in 284.22s (0:04:44)
4298 passed, 32 skipped, 35 deselected, 2 xfailed, 4 warnings in 308.65s (0:05:08)
```

## Mechanism

Every test leg passed with its deselected count stated. Two legs of each matrix
interpreter report the same totals (3346/5559/4298), and the per-leg summaries contain no
failed or error count. The six `::error::` strings in the log are the quarantine-list guard's
own source echoed by the runner (each followed by `exit 1` and `fi`), not emitted errors: no
line-start `##[error]` exists in 23,912 lines. This is a test gate, so a green suite is the
side effect.

## Next run must show

the 8 leg summaries again carry zero failed/error and the deselected counts, and no `##[error]` line appears at line start.

## Not done

No workflow fix and no issue comment for the caveats above; the verdict is documentation of
measured behaviour, not a repair.
