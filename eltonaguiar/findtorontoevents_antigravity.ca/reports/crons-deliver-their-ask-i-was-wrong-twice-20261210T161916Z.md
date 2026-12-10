# I claimed crons deliver 8% of their ask. Wrong twice — and the throttle already works

**Measured 2026-12-10T16:19:16Z** over the 24 h to now. Every number below is either per-workflow or explicitly marked as a cap.

## Retractions, all mine

1. **"Schedule delivery is 8% of ask."** I divided 266 schedule runs (from a **page-capped 1,000-run window**) by 3,328/day.
   The denominator was the cap.
2. **"meme-scanner-v2 delivered 100 runs."** 100 is exactly `per_page`. A cap, not a measurement.
3. **"crypto-winner-scan asks 100.1/day."** Its live cron is `2 */6 * * *` + `2 3 * * 0` = **4.14/day**, and it delivers 4. The
   100.1 came from a snapshot taken before the reduction and I published it as current.
4. **"355 scheduled workflows / 4,017 runs/day."** The census never filtered by live state, so disabled and retired files
   were counted as crons.

## What the measurement actually says

Per-workflow, top 10 active askers:

| workflow | ask/day | delivered 24 h | schedule | failures |
|---|---|---|---|---|
| meme-scanner-v2 | 56 | 100 (cap) | 86 | 29 |
| signal-engine | 49 | 49 | 48 | 1 |
| actions-failure-guardian | 48 | 47 | 47 | 3 |
| alpha-gainer-capture | 48 | 47 | 47 | 0 |
| alpha-quant-stack | 48 | 47 | 47 | 0 |
| claudes-test-portfolios | 48 | 51 | 47 | 0 |
| cross-aggregator | 48 | 50 | 48 | 1 |
| crypto-intraday-sim | 48 | 47 | 47 | 1 |
| momentum-catcher | 48 | 49 | 48 | 1 |
| multi-asset-scanner | 48 | 51 | 48 | 3 |
| **total** | **489** | **538** | | **110%** |

**GitHub honours the crons.** 98–106% of ask, excluding the one capped row.

## Endpoint limits that made the wrong number possible

- the repo-wide runs list **caps at 1,000 items** — page 11 returns nothing
- `total_count` is unusable: `?per_page=1`, `?event=schedule`, and `?event=schedule&created=>=…` all returned the **identical
  2,500**, so the event filter is ignored and the count is a constant

Repo-wide run counting has to be done per workflow.

## Corrected census (filtered by the API's own `state`)

| | |
|---|---|
| scheduled rows in the corpus | **346** |
| ask over all rows | 3,466/day |
| rows live-`active` | **332** |
| **ask over active rows** | **3,328/day** |
| `disabled_manually` | 6 |
| not in Actions | 8 |

The two dishonest rows at the top of my old table: `sports-data-snapshots` (**`disabled_manually`**, ask 96, delivered 0) and
`ml-battleground-c` (**404 — the file is `.yml.retired`**, ask 96, delivered 0).

## The throttle already landed — the histogram proves it

`meme-scanner-v2` by hour, `schedule` runs only:

| hours | runs/hour | regime |
|---|---|---|
| yesterday 17:00–23:00 | 7, 7, 7, 7, 8, 7, 7 | old `6-59/10` = 6/hour = **144/day** |
| today 04:00–15:00 | 2, 2, 2, 2, 2, 3, 2, 2, 2, 3, 2, 3 | new hourly crons ≈ **2.3/hour ≈ 55/day** |

So the 24 h total (102) is **a blend of two regimes and must not be quoted as the current rate.** The current rate is ~55/day,
and the change is working.

**It still fails 27 of 102 runs** on the same `data_freshness is not fresh` self-diagnosis. The throttle fixed the frequency;
it did not fix the freshness. That is the actual remaining problem, and more cron would not have solved it either.

## Environment note (why this report was written through the API)

The local corpus checkout is currently **unrelated to `origin/main`** — `git rev-list --left-right --count HEAD...origin/main`
reports **66 ahead / 876 behind with no merge-base** (this repo had a "main-only stripped reset"), and it is shared with other
agents: mid-cycle the working tree switched under me and `tools/check_workflow_yaml_duplicates.py` disappeared from HEAD while
still existing on `origin/main`. I therefore did **not** push from it, and I did **not** delete the 443 legacy
`WORKFLOWS/<slug>/workflow.yml` copies I had staged there — `origin/main` still has all 443, which is the correct state until
that cleanup is done deliberately from a clean clone.

## Rules

- **A repo-wide run count is not enumerable past 1,000 items**, and `total_count` lies (2,500 for three different filters).
- **Filter the census by live `state`** before publishing a frequency table.
- **A 24 h window that spans a deploy is two regimes** — bucket by hour before quoting a rate.
- **Never push from a checkout whose merge-base with `origin/main` is empty.**
