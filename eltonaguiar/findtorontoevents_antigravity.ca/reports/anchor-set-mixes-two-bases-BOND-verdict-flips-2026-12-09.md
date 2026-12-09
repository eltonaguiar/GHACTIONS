# The anchor set mixes two benchmark bases — and one published verdict flips — 2026-12-09 (wakeup 17)

## Correction to my own wakeup-16 report
In wakeup 16 I said the anchor's 10.7 was right and the pipeline should switch to total return.
**That was wrong and I have to retract it**: it would have moved BOND_TLT_TREND's anchor from -0.1 to
+3.31, rewriting the board and breaking a second anchor. I compared PC-09 in isolation and never
checked the other three.

## What the four anchors actually are
Computed independently from Yahoo daily bars over each anchor's own declared window:

| anchor | series | stored | price-only | total-return | basis it was built on |
|---|---|---|---|---|---|
| HERMES-N07 | SPY 1993-02-01..2026-12-04 | **8.6** | **+8.63** (d 0.03) | +10.58 (d 1.98) | **price-only** |
| BOND_TLT_TREND | TLT 2004-01-23..2026-05-07 | **-0.1** | **-0.07** (d 0.03) | +3.31 (d 3.41) | **price-only** |
| PC-09 | IWC 2009-12-28..2026-01-30 | **10.7** | +9.41 / +9.66 (d ~1.0) | **+10.72** (d 0.02) | **total-return** |
| ETF-SWEEP-1 | (series not stated) | 9.0 | - | - | unverified |

**Three of four are price-only. PC-09 is the single outlier**, adopted on 2026-12-08 when PENNY moved
from SPY to IWC — computed on a total-return basis while the rest of the canon is price-only.

So for the CI question: **the regenerated hub's 9.4 is the value consistent with the canon's dominant
convention**, and the anchor's 10.7 is the inconsistent one. My wakeup-15 conclusion (adopt 9.4) was
right; my wakeup-16 retraction was the mistake.

## The real finding is bigger than the anchor: the board is measured against hurdles that ignore dividends
Price-only benchmarks understate any dividend-paying index, and the error is not uniform:

| row | strat | bench (price-only) | excess as published | benchmark total return | excess on TR |
|---|---|---|---|---|---|
| **BOND_TLT_TREND** | 1.9 | -0.1 | **+2.0 BEATS** | **+3.31** | **-1.4 -> LAGS** |
| HERMES-N07 | 3.0 | 8.6 | -5.6 LAGS | +10.58 | -7.6 LAGS (worse) |
| PC-09 | 11.2 | 10.7 | +0.5 BEATS | 10.72 | +0.5 BEATS (unchanged, it was already TR) |

**BOND_TLT_TREND's published `BEATS_BENCHMARK` flips to `LAGS` under total return.** A long-bond
benchmark excluding ~3.3 pp/yr of coupon income is a hurdle 3.3 pp too low, and the row clears it by
2.0. This is the same shape as the repo's own recorded history of measurement bugs that read as edge
(forged TIME_EXIT rows, stale prices, display-vs-emitter blocklists) — a basis error that flatters the
strategy.

Note the direction is not one-sided: a too-low hurdle makes BEATS cheap, so it can also hide a LAGS
that should be worse (N07 goes -5.6 -> -7.6). The honest statement is that **every price-only
benchmarked row's `excess_ann_pct` is mis-scaled by the benchmark's dividend yield**, largest for BOND.

## Two separate fixes, do not conflate them
1. **CI unblock (mechanical):** PC-09 anchor `10.7` -> `9.4` to match the canon's own price-only
   convention. Requires `tools/anchor_canon.pin.json`, `tests/test_anchor_canon_is_pinned.py` L81,
   `tools/ci_anchor_gate.py` spec + docstring, and the markdown set (`test_anchor_canon_prose.py` fails
   on any outside `updates/` disagreement — 17 hits / 8 files).
2. **Board correctness (a decision, not a chore):** either declare `bench_basis` per row and compare
   like-for-like, or move every benchmark to total return and re-derive all four anchors. The second
   changes published verdicts (BOND flips) and should be a deliberate, recorded decision — not a
   side-effect of unblocking CI.

Doing (1) alone is safe and internally consistent. Doing (1) while believing it is (2) is how a board
gets quietly easier to beat.

## Note on my own process
Twice now (wakeup 14 and this cycle) I inferred elapsed run time without checking the clock and called
a live run "wedged". Both times it was minutes old: this run was 7 minutes in, not 45. Check `now`
before claiming a run is stuck.
