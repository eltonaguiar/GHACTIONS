# Runs/day is a bad proxy for cost: the 9 busiest workflows cost about what one slow one does

**Measured 2026-12-10T15:30:06Z** — live active list from the API, durations from each workflow's recent runs.

## The census, from the live API (not the corpus snapshot)

5 pages of `/actions/workflows` → **440 live workflows: 389 `active`, 51 `disabled_manually`**.

Of the 389 active, **324 carry a cron and ask 3,524 runs/day**; 7 active files have no stored YAML, so their contribution is
**unknown, not zero**.

| figure | value | why it differs |
|---|---|---|
| all stored rows | 4,017/day | **wrong** — includes 32 residue/disabled rows (see below) |
| corpus `workflow_state == active` filter | 3,500/day | close, but the corpus state is a snapshot that drifts |
| **live API active** | **3,524/day** | the honest number at this timestamp |

## The cost table

Durations are the median of up to 12 recent completed runs per workflow; `h/day` is `asked_per_day × median / 60`.

| workflow | asked/day | median | fail% | runner-h/day |
|---|---|---|---|---|
| `crypto-winner-scan` | 100 | **0.2 min** | 8 | **0.4** |
| `realtime-challenge` | 96 | 0.9 min | 0 | 1.5 |
| `sports-data-snapshots` | 96 | 0.6 min | 0 | 1.0 |
| `signal-engine` | 49 | 3.4 min | 8 | 2.8 |
| `actions-failure-guardian` | 48 | 3.2 min | 0 | 2.5 |
| `claudes-test-portfolios` | 48 | 2.1 min | 0 | 1.6 |
| `alpha-gainer-capture` | 48 | 1.2 min | 0 | 0.9 |
| `alpha-quant-stack` | 48 | 1.0 min | 0 | 0.8 |
| **sum of those 8** | **531** | — | — | **11.5** |

For comparison, from the same day's measurements:

| workflow | asked/day | median | runner-h/day |
|---|---|---|---|
| `alpha-engine-live` | **12** | **54 min** | **10.8** |
| `2hour_challenge` | 1 (weekdays) | 121.6 min | ~2.0 |
| `ci-tests` | 19.5/hour of activity | 11.9 min | ~81 at today's PR rate |

**The 8 highest-frequency workflows together ask 531 runs/day and cost 11.5 runner-hours. `alpha-engine-live` asks 12 runs/day
and costs 10.8.** A ranking by runs/day points at the wrong nine-tenths of the bill.

## Two errors of mine this cycle, both from trusting a stored field

1. **Residue rows inflated the census.** My first pass scanned every `WORKFLOWS/<slug>/latest/workflow.yml` and reported
   **4,017 runs/day**. It included `.retired` / `not_in_api` files that no runner loads: `ml-battleground-c` alone contributed
   **96/day** — and the API returns **0 runs** for it. 32 such rows were in the total.
2. **The corpus `workflow_state` is a snapshot that drifts both ways.** Filtering on it gave 3,500/day, but it marks
   `sports-data-snapshots` as `disabled_manually` while that workflow had **12 completed runs** in the window I measured, median
   0.6 min. So neither "all rows" nor "corpus-active" is the live population; only the API is.

That is the third census correction in this arc (stale duplicate YAML → residue rows → drifted `workflow_state`). The pattern is
consistent: **every stored field describing the population is a snapshot, and any rate whose denominator comes from a snapshot is
wrong by an unknown amount.** The fix in each case was one API enumerate, not more inference.

## What the answer actually is

- **Frequency reduction buys little.** The busiest workflows are already cheap per run (12 s to 3 min). Cutting
  `crypto-winner-scan` from 100 to 50 runs/day saves **0.2 runner-hours/day**.
- **Runtime is where the money is.** `alpha-engine-live`'s 54-minute job and `ci-tests`' 11.9-minute suite dominate. The
  already-merged #2062 (batch inserts) targets exactly that — step 55 inside the 54-minute job.
- **The one frequency cut that mattered was already made**: `meme-scanner-v2` 176 → 56/day, because its data-freshness guard
  reported CRITICAL regardless — more runs bought no freshness.
