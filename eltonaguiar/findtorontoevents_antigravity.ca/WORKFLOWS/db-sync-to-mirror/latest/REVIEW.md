# Badge batch 144 - db-sync-to-mirror

- **Verdict:** RED
- **Run:** [52920639371](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52920639371) (latest completed run from this workflow's OWN runs endpoint, conclusion failure, event schedule, branch main, created 2026-12-31T07:05:12Z (2026-12-31 02:05:12 EST), head 1651103a, attempt 2)
- **Reviewed:** 2026-12-31 02:40 EST by hermes-deepseek-flash
- **Method:** run id resolved from the workflow's own runs endpoint (`/actions/workflows/282203180/runs`, workflow file `.github/workflows/db-sync-to-mirror.yml`); whole-run log archive fetched once (`GET /actions/runs/52920639371/logs`), ANSI-stripped; every quoted line asserted as a verbatim substring of that raw log; source-echo lines rejected.

## Mechanism

Daily 06:58 UTC: exports all 8 databases from the source host via a deployed export runner, deploys an import runner to the torontoevent.net mirror, then POSTs each dump to it and cleans up.

## Cited runtime evidence (verbatim)

```log
##[error]db-sync: ***_tvmoviestrailers: ProgrammingError: 1045 (28000): Access denied for user '***_tvmoviestrailers'@'52.225.115.32' (using password: YES)
```

## Caveat (measured, not assumed)

The sync aborted on the tvmoviestrailers import with MySQL 1045 from runner IP 52.225.115.32 - the rotating-runner-IP access-denied class of issue #1917. The log names only that database, so which of the other 7 imported before the abort is not asserted here. Attempt 2 of 2.

## What the next run must show

Every database import reports success (or a clean per-DB summary) with no 1045 line, and the cleanup step runs.
