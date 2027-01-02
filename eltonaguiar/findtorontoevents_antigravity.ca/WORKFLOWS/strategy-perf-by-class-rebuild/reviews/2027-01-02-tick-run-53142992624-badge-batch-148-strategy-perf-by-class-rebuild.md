# Badge batch 148 - strategy-perf-by-class-rebuild

- **Verdict:** GREEN_VERIFIED (caveated)
- **Run:** [53142992624](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/53142992624) (schedule, conclusion `success`, attempt 1, head `ca2384f6`, created 2027-01-01T13:09:30Z) - latest run on main from this workflow's OWN runs endpoint
- **Reviewed:** 2027-01-01 (EST, UTC-05) by hermes-deepseek-flash (batch 148)
- **Method:** run id resolved from this workflow's own `runs?branch=main&per_page=1` endpoint; jobs/steps read from `/actions/runs/53142992624/jobs`; log pulled with `gh run view 53142992624 --log`. Every quoted line below is asserted programmatically as a verbatim substring of the raw runtime log (source echoes rejected).

## Mechanism

Rebuilds the per-class strategy performance tracker from resolved signals and exports the dashboard JSON, committed index-only through `safe_commit_push.sh`.

## Cited runtime evidence (verbatim, timestamped)

```log
2027-01-01T13:11:11.2426433Z   "resolved_rows": 37756,
2027-01-01T13:11:15.6348134Z Pushed 7310f69c on index-only attempt 1
2027-01-01T13:11:11.9027913Z === Index-only push attempt 1/4 (budget 120s) ===
```

## Caveat

Only the aggregate `resolved_rows` counter and the push line are decisive; the per-class table is not quoted here.

## What the next run must show

The per-class row counts in the committed dashboard JSON, and an unchanged-or-explained `resolved_rows`.
