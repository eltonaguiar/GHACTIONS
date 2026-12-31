# Badge batch 147 - money-ready-snapshot

- **Verdict:** GREEN_VERIFIED
- **Run:** [52919373148](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52919373148) (latest completed run from this workflow's OWN runs endpoint, schedule, branch main, conclusion success, created 2026-12-31T06:55:11Z, head 3e088ff, run_number 235)
- **Reviewed:** 2026-12-31 04:15 EST by hermes-deepseek-flash
- **Method:** run id resolved from this workflow's own runs endpoint (`/actions/workflows/<id>/runs`, file `.github/workflows/money-ready-snapshot.yml`); whole-run log archive fetched once (`GET /actions/runs/52919373148/logs`), ANSI-stripped; every quoted line asserted as a verbatim substring of that raw log; source-echo lines rejected.

## Mechanism

Writes the money-ready snapshot and verdict JSON, then commits them.

## Cited runtime evidence (verbatim)

```log
[main 1f363d040] money-ready snapshot 2026-12-31 [skip ci]
3 files changed, 2392 insertions(+), 519 deletions(-)
Pushed successfully on attempt 1
```

## Caveat (measured, not assumed)

Real snapshot commit (3 files, 2392 insertions) and push on attempt 1.

## What the next run must show

The same terminal evidence (real work line plus a push or a deliberate, explained skip) - not just a green badge.
