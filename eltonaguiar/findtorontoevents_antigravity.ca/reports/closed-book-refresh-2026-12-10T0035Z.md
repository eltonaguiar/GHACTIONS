# Closed book, re-measured: the loss is broad, not a few bad trades

**Payload:** `findtorontoevents.ca/audit/data/dashboard_data.json`, `generated_at 2026-12-09T21:00:35Z`, **3.6 h old** at
measurement (00:33Z). 29.0 MB, `recent_closed` **n = 3,500**, `pnl_pct` present on every row, 41 rows exactly 0.0 (1.2%).

## Headline

| | |
|---|---|
| mean | **−0.312 %** per closed trade |
| median | −1.143 % |
| win rate | **39.6 %** (1,387 wins / 2,072 losses) |
| profit factor | **0.83** |
| t-statistic | **−4.14** (negative beyond noise) |

## Per asset class, with the test that matters

A positive mean is not edge until it clears its own standard error. `t = mean / (sd / sqrt(n))`:

| class | n | mean % | sd % | t | reading |
|---|---|---|---|---|---|
| CRYPTO | 1,896 | −0.610 | 4.42 | **−6.01** | negative beyond noise |
| EQUITY | 801 | +0.062 | 5.83 | +0.30 | **not separable from zero** |
| ETF | 593 | +0.030 | 2.84 | +0.26 | **not separable from zero** |
| FOREX | 165 | −0.052 | 0.66 | −1.00 | not separable |
| BOND | 36 | −0.126 | 0.90 | −0.84 | not separable |
| COMMODITY | 9 | +0.985 | 2.59 | +1.14 | n too small to read |
| **ALL** | **3,500** | **−0.312** | 4.46 | **−4.14** | **negative beyond noise** |

EQUITY and ETF are often quoted as "the positive classes". At PF 1.03 they are break-even before slippage, and their
t-statistics (+0.30, +0.26) say the sign of that mean is not distinguishable from coin-flip over this sample. Six classes
tested means one of them lands above +0.26 by chance roughly half the time; nothing here survives a correction for that.

## Correction: the loss is not carried by a few catastrophes

An older note in this corpus records *"drop the worst 2 trades (N = 1,535) → mean +0.003 %"*. That was a **different
population** — 1,535 rows, not this 3,500-row book. On the full book, removing the worst trades does not rescue the
sign:

| removed | mean | t |
|---|---|---|
| none | −0.312 % | −4.14 |
| worst 1 | −0.305 % | −4.07 |
| worst 2 | −0.299 % | −4.00 |
| worst 5 | −0.284 % | −3.82 |
| worst 10 | −0.266 % | −3.60 |
| worst 50 | −0.151 % | −2.08 |

Fifty trades — 1.4 % of the book — have to be deleted before the mean reaches −0.15 %, and it is still negative at
t = −2.08. The 10 worst account for 15 % of the total loss (164 of 1,093 pct-points), so the tail matters but does not
explain the result: **the typical trade loses** (median −1.14 %, WR 39.6 %).

## Why this is the number to quote

`/audit`'s headline is a rolling-100 compounded figure (+162.62 %) against an additive ledger of −1,979.83 %; this file
is the additive one, per trade, cost-inclusive where the field exists. The gap between a headline and the book is exactly
what the corpus exists to expose, and the answer to "would this have made money" is: **no — mean −0.31 % per trade,
PF 0.83, driven by crypto (−0.61 %, t = −6.01), with every other class indistinguishable from zero.**

This does not test the Faber 200-day-MA allocation path, which is a separate, pre-registered strategy (Sharpe 1.01 vs
0.79 over 2008–2026). It tests the emitted pick book.
