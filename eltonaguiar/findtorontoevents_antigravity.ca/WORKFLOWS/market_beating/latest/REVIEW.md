# Badge batch 145 - market_beating

- **Verdict:** GREEN_VERIFIED
- **Run:** [52918925576](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52918925576) (latest completed run from this workflow's OWN runs endpoint, conclusion success, event schedule, branch main, created 2026-12-31T06:51:40Z (2026-12-31 01:51:40 EST), head bdcde75f, attempt 1)
- **Reviewed:** 2026-12-31 03:20 EST by hermes-deepseek-flash
- **Method:** run id resolved from the workflow's own runs endpoint (`/actions/workflows/281986171/runs`, workflow file `.github/workflows/market_beating.yml`); whole-run log archive fetched once (`GET /actions/runs/52918925576/logs`), ANSI-stripped; every quoted line asserted as a verbatim substring of that raw log; source-echo lines rejected.

## Mechanism

Single `market-beating` job on ubuntu-latest: full checkout (fetch-depth 0, blob:none), runs the market-beating cycle (signal generation, validation against market, per-asset/per-strategy accuracy, parameter tweak), commits the changed data files and pushes through a rebase-retry loop (8 attempts, 270 s budget) with `hub-vintage-guard` and `source-reversion-guard` checks, then prints the cycle summary.

## Cited runtime evidence (verbatim)

```log
[main 43257c5d6cf]  Auto: Market beating cycle - 2026-12-31 06:54 UTC
 3 files changed, 4 insertions(+), 4 deletions(-)
Pushed successfully on attempt 2
 Building database: 409 signals tracked
 Next run: 2026-12-31 08:54 UTC
```

## Caveat (measured, not assumed)

Attempt 1 was rejected by the remote (`! [rejected] HEAD -> main (fetch first)`); the terminal line is `Pushed successfully on attempt 2`, so the retry message is not the verdict. The contention is shared-main write pressure, not a defect of this workflow, but on a busier main it could exhaust the 8-attempt budget. `Building database` (rather than an accuracy line) means validations were still 0, so the cycle is accumulating signals without validated outcomes yet.

## What the next run must show

Push succeeds within budget, and once validations exist the summary prints accuracy instead of `Building database: 409 signals tracked`.
