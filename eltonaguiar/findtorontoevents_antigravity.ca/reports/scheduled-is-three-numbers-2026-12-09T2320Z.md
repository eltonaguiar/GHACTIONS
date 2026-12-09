# "Scheduled" is three different numbers in this corpus

**Measured 2026-12-09T23:20Z** from `data/workflows.json`.

| definition | count |
|---|---|
| `category == "scheduled"` | **341** |
| `triggers` contains `schedule` | **346** |
| `event_type == "schedule"` | **349** |

## Why they differ

**Eight rows carry a `schedule` trigger AND another primary event**, so `category` files them under the other one:

```
alpha-engine-bond, alpha-suite-daily-refresh, bt-backtest-trades-sync-2, ci-tests,
daily-stock-refresh, torontoevent-backtest-and-deploy-roocode, ...
```

`ci-tests` is the clearest: it runs on every push and also on a cron, and `category` calls it `main` because the push is
what matters operationally. All three counts are defensible; none of them is "the" number.

## The defect this surfaced

The page's definitions table said **"341 are scheduled (81%)"** while `readme.txt` said **341** and the trigger data said
**349**. I guarded that sentence to the `event_type` value (349) and thereby put **349 on the page beside a readme saying
341** - a new instance of the same unlabelled-figure problem, created by my own fix.

## What the page says now

```
349 rows carry a schedule trigger (76.2%), of which 341 are scheduled only — the other 8 also fire on push
or pull_request, which is why category counts 341 and event_type counts 349.
```

Four baked ids carry it: `c-guard-sched` 349, `c-guard-schedonly` 341, `c-guard-schedmix` 8, `c-guard-schedpct` 76.2.

**Rule, again:** a count of "scheduled workflows" is meaningless without the field it was counted from, in the same way
that a failure rate is meaningless without whether cancellations are included. Both have bitten this corpus on the same
day.
