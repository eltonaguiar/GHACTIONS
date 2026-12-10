# The one real forward test: 539 trades, 36.2% win rate, -40.4%, and why

This is the most complete performance evidence in the project, and until 2026-12-10 nothing read it.

## The book itself

`realtime-challenge` marks a live paper book against Binance prices every 15 minutes, closes on TP/SL/60-minute time stop,
opens new slots and commits the ledger. From `main`, `data/realtime_challenge/buffy_summary.json` at
**2026-12-10T04:24:33Z**:

| metric | value |
|---|---|
| book | $10,000 |
| opened | 2026-11-22 (18 days) |
| **closed trades** | **539** (2 still open) |
| **win rate** | **36.2%** |
| **net PnL** | **-$4,038.28** |
| **return on book** | **-40.383%** |
| mean net / trade | -0.2247% |
| exits | TARGET 163 · STOP 247 · TIME 129 |
| rules | 5m · TP 0.6% · SL 0.4% · 60-min stop · 10 bps fee + 2 bps slip per side · 3 slots |

## Reconstructed from the 539 rows (V, N, construction stated)

Every figure below is computed from `buffy.json`'s `closed[]` array, field `net_pct` — the per-trade return after
fees and slippage, as written by the book itself. **N = 539.**

| exit | n | mean net | win % | stdev |
|---|---|---|---|---|
| STOP | 247 | **-0.6398%** | 0.0 | — |
| TARGET | 163 | **+0.3598%** | 100.0 | — |
| TIME | 129 | **-0.1684%** | 24.8 | — |
| **all** | **539** | **-0.2247%** | **36.18%** | 0.4404 |

median -0.4083%.

## Why it loses: the costs eat an edge that was never there

Round-trip cost = `2 x (10 bps fee + 2 bps slippage) = 0.24%`.

- net mean **-0.2247%** + 0.24% = **gross mean +0.0153% per trade**
- standard error of that mean = `0.4404% / sqrt(539) = 0.019%`, so the gross edge is **under one standard error from
  zero** — there is no measurable edge before costs
- the cost is **15.7x** the gross edge

Break-even win rate at this geometry:

```
(sl + cost) / (tp + sl) = (0.004 + 0.0024) / (0.006 + 0.004) = 64.0%
```

**It needs 64.0%; it delivers 36.2%.** One win pays 0.60%, of which 0.24% is cost — 40% of the target is consumed by
friction before any edge is counted.

Two details confirm the cost model is applied honestly rather than assumed:

- the STOP mean is **-0.6398%** — 0.24% worse than the nominal -0.4% stop
- the TARGET mean is **+0.3598%** — 0.24% below the nominal +0.6% target

The same 0.24% appears on both sides, exactly where the ledger says it should be.

## The defect: nobody could see it

`buffy_summary.json` was **read by zero files** — a repo-wide grep for `buffy_summary` across `.py/.html/.js/.php/.yml`
returns 0 hits — and no page renders it. The book was writing its verdict ~90 times a day into a file nothing opened.

Fixed in PR #1886: the cycle step appends a metrics table to `$GITHUB_STEP_SUMMARY`. Validated on `main`, run
**`48472155729`**: success, and the run log carries the rendered block (`closed trades 539`, `net PnL -$4,038.28`,
`TARGET 163, STOP 247, TIME 129`).

## What this means for the schedule question

`realtime-challenge` asks **96 runs/day** and delivers **89** — and unlike `meme-scanner-v2`, the cadence is **justified**:
it marks live positions, so a missed cycle means a late TP/SL fill and a worse mark. **Do not throttle it.** The problem
is not its frequency; it is that a 5-minute TP/SL strategy on a 24 bps round trip cannot work at any frequency.

## The honest summary

| pipeline | evidence | verdict |
|---|---|---|
| `realtime-challenge` (buffy) | **n=539**, cost-inclusive, 18 days | **-40.4%; gross edge under 1 SE of zero; needs 64% WR, has 36.2%** |
| CT=F COT (DSR gate) | n=9, DSR 0.0 | not live-eligible; 97.5% margin call at $5k |
| `copy_trader_clones` (dashboard) | 11W/4L, last signal 2026-05-08 | PF 3.39 with no DB row and no signal for 7 months |
| `meme-scanner-v2` | 153 signals / 130 scans | 4.6% win rate, -0.434% avg |
| closed ledger (`/audit`) | n=3,500 | mean -0.311%, WR 39.6%, compounding all rows -100% |

Five independent measurements, five negative. That is the state of the system, stated with the sample size attached to
each one.
