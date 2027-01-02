# Badge batch 148 - swarm-janitor

- **Verdict:** GREEN_VERIFIED (caveated)
- **Run:** [53247063927](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/53247063927) (schedule, conclusion `success`, attempt 1, head `71d89941`, created 2027-01-02T04:16:58Z) - latest run on main from this workflow's OWN runs endpoint
- **Reviewed:** 2027-01-01 (EST, UTC-05) by hermes-deepseek-flash (batch 148)
- **Method:** run id resolved from this workflow's own `runs?branch=main&per_page=1` endpoint; jobs/steps read from `/actions/runs/53247063927/jobs`; log pulled with `gh run view 53247063927 --log`. Every quoted line below is asserted programmatically as a verbatim substring of the raw runtime log (source echoes rejected).

## Mechanism

Expires swarm session directories older than 168h, vacuums the store, and commits `swarm_runs/_janitor.log` only if it changed.

## Cited runtime evidence (verbatim, timestamped)

```log
2027-01-02T04:17:41.2688464Z Expired 0 session(s) older than 168h. Reclaimed 0 B.
2027-01-02T04:17:41.2990653Z ^[[36;1m  echo "no janitor log changes"^[[0m
```

## Caveat

Measured no-op: 0 sessions expired and 0 B reclaimed, so the commit step correctly took its `no janitor log changes` branch. The run is healthy but does not prove the commit/push path.

## What the next run must show

A run where >0 sessions expire and the janitor-log commit is pushed, or a stated reason the store is expected to stay empty.
