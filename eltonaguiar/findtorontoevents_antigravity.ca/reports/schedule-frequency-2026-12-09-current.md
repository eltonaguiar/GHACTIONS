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

---

## CORRECTION 21:05Z — the "~56% delivered" figure was an instrument artefact

The line above said `meme-scanner-v2` "delivered 98 in 24h — GitHub ran ~56% of what the cron asks". **That is wrong.**

The count came from a single page of runs (`per_page=100`). A workflow that runs **151 times a day cannot show more
than 100 runs in one page**, so "98 in 24h" was the *page size*, not the delivery. Measured properly by paginating
300 runs:

```
meme-scanner-v2   n=300  span=1.92d  in24h=151  avg/day=156.3     ask 176  ->  89% delivered
realtime-challenge n=300 span=3.26d  in24h= 89  avg/day= 92.0     ask  96  ->  96% delivered
claudes-test-portfolios n=300 span=6.10d in24h=53 avg/day=49.1    ask  48  -> 102% delivered
```

**GitHub is delivering 89–102% of what these crons ask, not 56%.** The instrument was capped and the cap was
reported as the measurement.

## Measured ask across the whole repo

Parsing every `cron:` line in the 346 scheduled workflows (comments stripped, minute×hour fields expanded):

**3,619 expected runs/day.** The top 20 workflows account for **897/day (25%)**, and they delivered **874/day — 97%
of ask.** The single biggest ask is `meme-scanner-v2` at 176/day; fifteen workflows sit at 48/day.

## What this changes

The earlier reading ("GitHub is already dropping half the runs, so cutting the cron won't help") is **wrong**.

Delivery is near-complete, so **frequency reduction is a real lever**: halving the 20 busiest crons removes ~450
runs/day, roughly 12% of all scheduled runs, and the saving is proportional, not swallowed by throttling. The
question is no longer "would it help" but "which of the 48/day workflows needs 48 a day".

## Instrument rule

**A capped page is not a count.** When measuring rate, either paginate until `len(runs) < per_page`, or divide by the
span the runs cover — never compare a one-page count with a per-day expectation. This is the second time today that a
plausible number was produced by the measuring tool rather than by the system (the first: ANSI escapes rendered as
the literal `^[[`, making 255 log lines look like real output).
