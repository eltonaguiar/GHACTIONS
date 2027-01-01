# Verify crypto-winner-scan - 2026-12-31 (badge-only backlog, batch 18)

- Run: 53062855202 (schedule, main, success, created 2027-01-01T00:33:13Z)
- Verdict: **PROVISIONAL_GREEN**
- Evidence class: log-verified (quoted lines asserted as exact substrings of this run's ANSI-stripped log)

```log
2027-01-01T00:33:24.8446686Z Total signals: 626
2027-01-01T00:33:24.8446946Z Win rate: 40.4%
```

Failure run 53014950373 (schedule, main, failure):

```log
2026-12-31T18:52:12.8380950Z Error: Database connection failed
```

## Mechanism

The 00:33Z run really computed the leaderboard (626 signals), so the green badge is backed - but only provisionally: the three runs before it (53014950373 18:13Z, 52963016242 12:16Z, 52915030214 06:20Z) all failed, and the one I opened ends with the scan endpoint answering JSON `Error: Database connection failed` - a server-side DB failure on findtorontoevents.ca, not a client or key problem (the endpoint was reached and answered). The workflow flaps between success and DB failure; the badge only shows the last run.

## Next run must show

five consecutive green runs with a Total signals line and no Database connection failed, or the DB cause fixed

## What this review did NOT do

No workflow YAML change, no PR, no issue comment for this row.
