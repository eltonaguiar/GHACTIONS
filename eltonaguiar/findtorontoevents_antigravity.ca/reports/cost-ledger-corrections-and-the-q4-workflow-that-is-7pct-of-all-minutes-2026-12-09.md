# The #2 cost centre in this estate is a Q4 workflow nobody reviews, and the waste split is wrong — 2026-12-09

Derived entirely from `_state/usage/2026-12/*.csv` — no GitHub API. Machine-readable copy:
`_state/cost-and-load-2026-12-09.json`.

## The window has no dates
Every `meta.json` records `cost.window = "2026-12 export (windows A+B)"`. Two exports are summed, and
neither carries dates. A total with no dates has no rate: **minutes/day and utilisation cannot be derived from
it**. The only load evidence in this corpus is the live probe — 19 in progress / 5 queued against a 20-slot
public-repo cap, with `audit-dashboard` pending 33 min after its schedule (wakeup 97).

Window B: **157,170 min over 42,280 runs** (3.717 min/run, 387 workflows).
Window A: 48,595 min over 13,573 runs (364 workflows).
`INDEX.json` reports 156,398 min / 378 workflows — 772 min and 9 rows lower than the export it summarises. Both are
defensible; quoting either without its filter is not.

## Correction: ci-tests is 72.8% of waste, not ~55%
Waste recomputed as `failure_pct × minutes` per workflow: **11,772 min = 7.5% of window B**.

| workflow | wasted min | share of all waste | failure | total min |
|---|---|---|---|---|
| `ci-tests.yml` | **8,567** | **72.8%** | 60.73% | 14,106 |
| `audit-dashboard.yml` | 1,541 | 13.1% | 27.27% | 5,649 |
| `genome-daily-pipeline.yml` | 254 | 2.2% | 13.04% | 1,947 |
| `qa-market-validation.yml` | 242 | 2.1% | 11.11% | 2,177 |
| `copy-trader-intelligence.yml` | 144 | 1.2% | 2.13% | 6,750 |

The page says "ci-tests is ~55% of waste". It is **72.8%**, and two workflows are 85.9% of all waste. Both numbers
matter for the same reason: fixing two files is the entire waste programme.

## The find: `discord-bot.yml` is 7.2% of all runner-minutes, and no metric can see it
| | |
|---|---|
| minutes | **11,338** |
| runs | **33** |
| min/run | **343.6** (5h44m) |
| share of all minutes | **7.2%** — #2 after `ci-tests` |
| failure rate | 0.00% |
| verdict / quadrant | **BY_DESIGN / Q4** ("fill evidence last") |

Its own header says it plainly:

```yaml
name: Discord Bot  Persistent
# Keeps the Discord bot alive so !fc-pro and other commands work on-demand.
# GitHub Actions max is 6h per job. We run 5h 50m then dispatch a restart.
timeout-minutes: 355            # 5h 55m
...
  timeout 20400 python discord_bot.py    # 5h40m
...
- name: Self-restart  dispatch new run
  if: always()
  run: gh workflow run discord-bot.yml
```

So a Discord bot is implemented as a **perpetual self-redispatching Actions job**. It holds roughly **one of the 20
hosted-runner slots continuously** — ~5% of the estate's entire capacity — and *by construction* it never fails, so:

- its failure rate is 0%, so it contributes nothing to "waste";
- its run count is 33, below the `runs ≥ 100` threshold, so its quadrant is cold;
- Q4 means "fill evidence last", so no cost review ever opens it.

**A quadrant computed from `failure% × runs` is structurally blind to per-run cost.** The cheapest way to find
this class in future is to sort by `minutes` and ignore the quadrant entirely — the top ten are **41.3% of all
minutes**, and only three of them (ci-tests, audit-dashboard, copy-trader in miniature) would ever appear on a
failure-driven worklist.

**Recommendation:** move the bot off the CI queue (VM or worker), or budget the permanent slot explicitly. Until
then the estate is running at 19–20 concurrent jobs against a cap of 20, with one of them permanently spent on a
chat bot.

## Also recorded
- `data/phantom-runs-2026-12-09.json` — 355 runs from one branch push, all failing at YAML parse. They are counted
  as failures for 355 different workflows in every figure above.
- `_state/api-budget.json` — the shared core quota was exhausted to 0/5,000 at 09:34Z and reset at 09:43:58Z. All
  of this analysis is reproducible with **zero** API calls by reading the CSVs; that is the lesson.
