# Is the financial pipeline worth anything? Measured on today's payload — plus two defects found in it

**Payload `generated_at` 2026-12-10T09:24:56Z**, fetched from `https://findtorontoevents.ca/audit/data/dashboard_data.json`
(served gzip, 1.13 MB on the wire).

## Construction, stated up front

- **V**: `picks.recent_closed` — **n = 3,500** rows. The payload's own `summary` says total closed is 17,628 with 9,152
  "valid" and 7,890 integrity-excluded, so this book is a **recent window**, not the full history.
- **Cost**: `after_cost_net_per_trade` is a documented field on every row and is **null in all 3,500**. Net figures below
  therefore subtract a **flat 0.24%** per trade from gross `pnl_pct`, and are labelled as an assumption, not a measurement.
- These are **paper** picks. Nothing here is evidence of realised capital.

## The whole book

| | |
|---|---|
| rows | 3,500 |
| WON / LOST / CLOSED | 1,367 / 2,087 / 46 |
| win rate | **39.1%** |
| mean gross pnl/trade | **−0.3087%** |
| sum of gross pnl | **−1,080.4%** |
| mean net after 0.24% | **−0.5487%** |

## Per producer (N ≥ 20) — 34 strategies, 11 net-positive after cost

| N | strategy | WR% | gross% | net% | sum gross% |
|---|---|---|---|---|---|
| **953** | `luxalgo_confluence` | 39.7 | −0.032 | −0.272 | **−30.8** |
| **187** | `extreme_fear` | 29.4 | **−2.033** | −2.273 | **−380.2** |
| 145 | `rs-breakout-scout` | 52.4 | +0.649 | **+0.409** | +94.1 |
| 114 | `momentum-factor` | 46.5 | −0.153 | −0.393 | −17.4 |
| 111 | `stochrsi_macd_combo` | 25.2 | −0.739 | −0.979 | −82.0 |
| 105 | `crypto_rsi_whaleconfirmed_v1` | 55.2 | +0.251 | +0.011 | +26.4 |
| 99 | `rsi-divergence-scout` | 39.4 | −0.472 | −0.712 | −46.7 |
| 49 | `donchian-stock-breakout` | 57.1 | +1.869 | **+1.629** | +91.6 |
| 48 | `vwap-reversion-scout` | 54.2 | +0.816 | +0.576 | +39.2 |
| 42 | `mtf-align-scout` | 54.8 | +1.127 | +0.887 | +47.3 |
| 28 | `post-earnings-rev-scout` | 57.1 | +1.093 | +0.853 | +30.6 |
| 23 | `golden-cross-stocks` | 60.9 | +0.934 | +0.694 | +21.5 |
| 22 | `gap-and-go-stocks` | 50.0 | +2.417 | +2.177 | +53.2 |

**The answer to "would it have been profitable": no, not as a book.** V=3,500, −0.55% per trade net, −1,080% gross summed.
The two largest producers by volume are negative, and `extreme_fear` alone (N=187 at 29.4% WR, −2.03%/trade) accounts for
**−380%** of the −1,080%.

**But not uniformly worthless.** `rs-breakout-scout` is net-positive at **N=145**, the only strategy with N>100 that clears
cost — that is the one candidate worth a forward test rather than a scrape. A separate equity/ETF group — the six mean-reversion and breakout rows with N between 22 and 49 in the table above — is
net-positive individually, which is too thin to trust and consistent with selection rather than edge.

## Defect 1 — the cost-adjusted field is empty

`after_cost_net_per_trade` exists on every closed row and is **null in 3,500 of 3,500**. A field named for net-of-cost PnL
that carries no values is worse than an absent field: it invites a reader (or a downstream gate) to assume net figures are
being used. Either populate it or remove it.

## RETRACTED — "Defect 2" was not a defect (corrected 2026-12-10T13:25Z)

I filed the 4 below-gate visible rows as a display leak. **They are not.** Verified in the same cycle:

- all four carry `_below_gate: true` **and** `_visibility_floor: "per_class"`;
- they are produced by `dashboard_generator._apply_per_class_visibility_floor` (`PER_CLASS_ACTIVE_FLOOR`, **default 2 per
  class**), whose stated purpose is to keep an asset class from rendering empty — the "shadow, tag don't reject" policy the
  README already describes for phase-1 gates;
- the **live page** renders an amber **BELOW GATE** badge for them, tooltip: *"Below the admission gate: this pick did NOT pass
  passes_active_gate. It is shown only because the per-class visibility floor keeps the asset class from rendering empty
  (PER_CLASS_ACTIVE_FLOOR, default 2 per class)."* Added 2026-12-09 for exactly this case.

So the display is honest and my claim of 23.5% "failing the gate the README says filters it" was wrong.

### What the real defect is: the README, not the display

`README.md` said active picks are "filtered by … `passes_active_gate` before display" and **omitted the floor**. A reader
comparing that sentence against a visible row marked `_gate_passed=false` would conclude the filter leaked. PR **#2035** adds
the floor, the three tag fields, the badge and the measured 4-of-17 figure to that line. No code or admission rule changes.

### Method note

This is the second time in this arc that a payload field whose name asserts one thing (`_gate_passed: False`) turned out to
describe another (`_below_gate: true` = shown-by-floor). **Read the generator before calling a tagged row a leak**, and check
the rendered page — a badge in the HTML settles in one request what the payload alone cannot.
