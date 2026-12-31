# Verify torontoevent-deploy-riseoftheclaw - 2026-12-31 (badge-only backlog, this tick's unit)

- Run: 52959525195 (schedule, main, success, created 2026-12-31T11:51:21Z, head 3265ed1408c37ffe71a52e12ea3e037179def1aa)
- Verdict: **GREEN_VERIFIED** (unchanged)
- Evidence class: log-verified (quoted lines asserted as exact substrings of this run's ANSI-stripped log)

```log
 Deployed 67 files to findtorontoevents.ca (50webs)
primary_live: 4/4 dashboards
mirror_live: 5/5 dashboards
```

## Mechanism

A real side effect with an out-of-band check: 67 files uploaded to each FTP host, then the
workflow's own curl probe found 4/4 primary dashboards and 5/5 mirror dashboards returning 200.
The `::warning::` strings in this log are all inside echoed `run:` source (workspace-recovery
script), and no line-start `##[warning]`/`##[error]` was emitted.

## Next run must show

the next run reports the same live counts (4/4 primary, 5/5 mirror) and 67 files deployed, with no `riseoftheclaw not deployed` annotation.

## Not done

No workflow fix and no issue comment for the caveats above; the verdict is documentation of
measured behaviour, not a repair.
