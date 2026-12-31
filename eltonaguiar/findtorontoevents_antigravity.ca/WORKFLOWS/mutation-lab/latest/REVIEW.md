# Badge batch 143 - mutation-lab

- **Verdict:** GREEN_VERIFIED
- **Run:** [52918026981](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52918026981) (latest from this workflow's OWN runs endpoint, conclusion success, event schedule, branch main, created 2026-12-31T06:44:30Z (2026-12-31T01:44:30Z UTC), head 557513f6, attempt 1)
- **Reviewed:** 2026-12-31 02:01 EST by hermes-deepseek-flash
- **Method:** run id resolved from the workflow's own runs endpoint (`/actions/workflows/282000501/runs?branch=main`, workflow file `.github/workflows/mutation-lab.yml`); whole-run log archive fetched once (`GET /actions/runs/52918026981/logs`), ANSI-stripped; every quoted line asserted as a verbatim substring of that raw log; source-echo lines rejected.

## Mechanism

Strategy-evolution pipeline: `scout` ranks winners/losers, 9 `mutate-*` jobs generate inverted/amplified/hybrid variants per symbol and backtest them against quality gates, then `promote` turns surviving mutations into live picks and commits them.

## Cited runtime evidence (verbatim)

```log
Scout complete: 8 winners, 9 losers
PROMOTE: Written 22 picks to genome/data/mutation_lab_picks.json
Pushed successfully on attempt 3
```

## Caveat (measured, not assumed)

The `digest-mismatch: error` lines repeated across every mutate job are the echo of an action INPUT (`digest-mismatch: error` inside the `with:` block), not a failure: each download reported `Artifact download completed successfully.` with the expected sha256. The promote push needed 3 attempts (`No new diff, but local HEAD is ahead of origin/main` twice) but ended with the terminal `Pushed successfully on attempt 3`.

## What the next run must show

The next scheduled run still promotes a nonzero pick count and its push ends with a terminal success line (attempt count may vary).
