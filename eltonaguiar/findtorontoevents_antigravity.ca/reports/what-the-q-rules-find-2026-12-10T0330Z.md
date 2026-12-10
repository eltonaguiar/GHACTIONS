# What the repo's own Q-rule framework finds - 421 workflows, 52 blocking violations

Run `48461752624` (dispatched 2026-12-10T03:06Z after the baseline fix), aggregate score **96.7/100**, 421 workflows
scanned, 0 parse errors.

## By rule

| rule | name | severity | count |
|---|---|---|---|
| Q6 | orphan-artifact | P2 | **162** |
| Q1 | cron-stampede | P2 | **59** |
| Q7 | **silent-failure** | **P0** | **27** |
| Q10 | dead-schedule | P2 | 25 |
| Q5 | **duplicate-producer** | **P0** | **19** |
| Q9 | secret-sprawl | P2 | 19 |
| Q3 | write-all-default | P1 | 6 |
| Q4 | self-push-without-skip-ci | P2 | 4 |
| Q11 | dispatch-default-shadows-var | P2 | 1 |
| Q2 | unpinned-action | P1 | **0** |
| Q8 | missing-timeout | P1 | **0** |

Q2 and Q8 at zero are the result of earlier cleanups; the two P0 classes are the live ones.

## Q5 - duplicate producers, the "where does the output go" question answered by the tool

Nineteen artifacts are written by more than one workflow. The worst:

| artifact | workflows writing it |
|---|---|
| `data/freshpicks_gate_state.json` | **6** |
| `trading_results.json` | 4 |
| `copy_trader_intel/data/polymarket_picks.json` | 3 |
| `copy_trader_intel/data/polymarket_trader_profiles.json` | 3 |
| `signal_aggregator/data/master_picks_history.json` | 3 |
| `signal_aggregator/data/master_picks_tracker.json` | 3 |
| `alpha_engine/data/active_picks.json` | 2 |

`alpha_engine/data/active_picks.json` is the one `/audit` reads - two workflows write it, which is the mechanism behind the
`active_picks_store.py` single-owner work. `freshpicks_gate_state.json` with six writers is the largest race surface in the
repo and has no single-owner primitive at all.

## Q1 - cron stampede, which is the frequency lever

| minute | workflows |
|---|---|
| `:41` | **14** |
| `:1`, `:35` | **13** each |
| `:43` | 12 |
| `:3`, `:14` | 11 each |
| `:2` | 10 |

Fifty-nine collisions. Nothing breaks at 14 workflows on one minute directly - but each one queues for a runner at the same
instant, which is exactly how a 30-minute job slips to 50 minutes and a 3-hour schedule loses its fire. This is the same
lever as the frequency question, expressed as a scheduler fact rather than a cron count: **spreading the busiest minutes is
cheaper than deleting workflows.**

## Q7 - twenty-seven gate-shaped steps that swallow failure

Named instances include:

- `A/B Analysis + Zero-PnL Audit` - "gate-shaped step swallows failure: Verify all Tier-..."
- `Daily Picks Snapshot` - three separate steps
- `Deals & Freebies Verify & Refresh` - six steps
- `Meme Coin Scanner v2` - "gate-shaped step swallows failure: Health..."
- `Pick Data Quality Gate` - "…: Run pick-data-quality g..."
- `Multi-Asset Copytrader Scanner v2`
- `Sports Betting Odds Refresh & Auto-Settle` - two steps

Each is a step that reads like a check but cannot fail the job. Several are the same workflows the corpus already carries as
SILENT_FAILURE/MASKED, which means the corpus and the framework agree on the class - the framework just counts it
mechanically.

## Lowest-scoring workflows

| workflow | score |
|---|---|
| Deals & Freebies Verify & Refresh | **0** |
| Daily Picks Snapshot Crypto, Forex & Stocks | 25 |
| Cross-System Signal Aggregator | 48 |
| A/B Analysis + Zero-PnL Audit | 50 |
| Meta-Strategy Permutation Engine | 50 |
| Sports Betting Odds Refresh & Auto-Settle | 50 |
| Meme Coin Scanner v2 Fixed & Monitored | 62 |

`Deals & Freebies` scoring 0 with six swallowed gates is the single worst-built workflow in the repo by this measure.

## Caveat

These 52 are **baselined**, which means "known and tolerated", not "clean". The gate now fails on the 53rd - and on any
per-rule count that grows - but it says nothing about whether the 52 should still be tolerated. Q5 and Q7 are P0 and
baselined anyway, which is worth a deliberate decision rather than an inherited baseline.
