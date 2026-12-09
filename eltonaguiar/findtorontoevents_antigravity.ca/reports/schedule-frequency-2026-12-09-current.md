# Current schedule frequency — three of the four "busiest" claims are stale

Measured 2026-12-09T20:30Z from the live YAML on `main` (**commented-out `cron:` lines excluded**) and from
`/actions/workflows/<wf>/runs` over the trailing 24 hours.

| workflow | live crons | expected/day | delivered in 24h | corpus claim |
|---|---|---|---|---|
| `meme-scanner-v2` | `6-59/10 * * * *`, `28 */3 * * *`, `29 * * * *` | **176** | 98 | "96/day" |
| `tv-paper-tpsl-watchdog` | `11 * * * *` | **24** | 62¹ | "96/day" |
| `gainer-predictor` | `3 * * * *` | **24** | 33¹ | "48/day" |
| `crypto-winner-scan` | `2 */6 * * *`, `2 3 * * 0` | **4.1** | 4 | "96/day" |

¹ Delivered > expected because the 24-hour window straddles a cron change made today.

## What changed, and who changed it

Both reductions are already in the YAML on `main`, with the reasoning written next to the cron:

- **`tv-paper-tpsl-watchdog`** carries a 2026-12-09 note: the cron *was* `11,41 * * * *` (48/day) while the
  inline label said "Every 15 min"; measured 77 runs/24h at 39 s each, "every one a standby no-op". Cut to
  hourly, label fixed.
- **`crypto-winner-scan`** has its `*/15` line commented out: *"was */15, */6h + weekly triggers below are
  sufficient, saves ~2880 min/month"*. Live cadence is 4/day plus a weekly self-learning run.

So the answer to "can the most frequent jobs be reduced" is: **two of them already were, today, and the
corpus still quotes the old numbers.**

## The actual busiest workflow

`meme-scanner-v2`, at **176 expected runs/day** (144 from the 10-minute cron alone) — and it delivered 98 in
24h, i.e. **GitHub ran about 56% of what the cron asks for**. That is the row that also prints
`Data Freshness: CRITICAL` and exits 0. The busiest workflow in the repo is the one with the defect.

## Measuring error to avoid

My first extraction reported `crypto-winner-scan` at `*/15` and `tv-paper-tpsl-watchdog` at hourly while its
runs came twice an hour. Cause: a regex over `cron:` that did not skip **commented** lines, so a disabled cron
read as live. Strip comments before parsing YAML, and reconcile the cron against delivered runs — a cron the
scheduler is silently dropping looks identical to a cron that fires.

## Rule

A frequency claim needs three things: the **live** cron (comments stripped), the **expected** runs/day derived
from it, and the **delivered** count from the API for a stated window. Any two of the three can agree while the
third is wrong.
