# Badge batch 148 - test-portfolios

- **Verdict:** GREEN_VERIFIED (caveated)
- **Run:** [53247529796](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/53247529796) (schedule, conclusion `success`, attempt 1, head `59921399`, created 2027-01-02T04:21:27Z) - latest run on main from this workflow's OWN runs endpoint
- **Reviewed:** 2027-01-01 (EST, UTC-05) by hermes-deepseek-flash (batch 148)
- **Method:** run id resolved from this workflow's own `runs?branch=main&per_page=1` endpoint; jobs/steps read from `/actions/runs/53247529796/jobs`; log pulled with `gh run view 53247529796 --log`. Every quoted line below is asserted programmatically as a verbatim substring of the raw runtime log (source echoes rejected).

## Mechanism

Runs the six battleground test portfolios (Keltner-only through walk-forward survivors), ranks a leader and commits `battleground/data/test_portfolios.json`.

## Cited runtime evidence (verbatim, timestamped)

```log
2027-01-02T04:22:35.1473862Z   LEADER: Portfolio D: Best Per-Trade ($996.59, -0.34% ROI)
2027-01-02T04:22:44.2841977Z [main 4dd92a968] Portfolio tracker update 2027-01-02 04:22 UTC [skip ci]
2027-01-02T04:22:46.8024908Z Pushed successfully on attempt 1
```

## Caveat

The leader is Portfolio D at $996.59 (-0.34% ROI) on a nominal $1,000 book: the tracker works, the book is slightly negative. No failure marker in the log.

## What the next run must show

The per-portfolio equity table in the committed JSON, and a leader that is not merely the least-bad book.
