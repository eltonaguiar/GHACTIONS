# Would the board be profitable if traded? Measured on the live payload — 2026-12-09 15:04Z

**Construction (so the number is falsifiable):** `findtorontoevents.ca/audit/data/dashboard_data.json`,
`generated_at 2026-12-09T15:04:13Z`; population `picks.recent_closed`, **N = 3,500 rows**; value field
`pnl_pct` (percent per pick, sign = direction-adjusted); grouping field `source_system`. The payload's
own `summary` reports 17,479 closed, 9,001 in the headline denominator and 9,503 resolved, so this is
the 3,500-row recent window, **not** the full book — quote the window with the number.
Statistics: mean, median, win rate (pnl > 0), one-sample t against zero. No costs are subtracted; the
book is already negative before any spread.

## The answer

| slice | N | mean pnl% | median | WR | t | sum |
|---|---|---|---|---|---|---|
| **all recent_closed** | 3,500 | **−0.311** | −1.170 | 39.6 % | **−4.14** | −1,088.8 pp |
| excluding the two losers | 1,535 | **+0.003** | — | 39.2 % | **+0.03** | +4.4 pp |

The whole book is **significantly negative**, and the significance comes from two sources. Remove them
and the remainder is **exactly zero** (t = +0.03 on n = 1,535) — not "modestly profitable", not "close",
statistically indistinguishable from no edge at all.

`kimi_riseoftheclaw` + `ml_bg_system_f` contribute **−1,093 pp** of the **−1,089 pp** total.

## Per source, every group with N ≥ 30

| source | N | WR % | mean % | sd | t | sum pp |
|---|---|---|---|---|---|---|
| kimi_riseoftheclaw | 1,767 | 41.1 | −0.37 | 4.91 | **−3.18** | −657 |
| luxalgo_filters | 1,055 | 41.8 | +0.08 | 3.65 | +0.72 | +85 |
| ml_bg_system_f | 198 | 28.3 | −2.21 | 5.68 | **−5.46** | −437 |
| alpha_engine | 165 | 32.7 | −0.32 | 2.55 | −1.61 | −53 |
| battleground | 103 | 51.5 | +0.13 | 1.75 | +0.75 | +13 |
| crypto_signal_engine | 73 | 12.3 | −0.65 | 2.59 | **−2.15** | −48 |
| super_signals | 38 | 34.2 | −2.34 | 5.68 | **−2.54** | −89 |

**No source has a significant positive expectancy.** The two largest positive sums are `luxalgo_filters`
(t = +0.72) and `battleground` (t = +0.75) — both indistinguishable from zero. Four sources are
significantly negative. Anything outside this table has N < 30 and cannot be judged: `aggregated_picks`
shows +8.87 % mean on 7 picks and `copy_trader_clones` 84.6 % WR on 13 — those are anecdotes, and the
corpus rule applies: state the population or the number is not a number.

## What the page shows versus what the book holds

`picks.active` = **22** rows while `picks.active_raw` = **5,050** — **99.56 % withheld** by the gates.
So the displayed board is a 0.44 % slice of emitted signals, and its realised record (the table above)
is where any claim about profitability has to be tested. A 22-pick display cannot out-earn a
−0.31 %/pick book behind it.

## Disposition

* Nothing here is worth trading as-is. The two negative sources are not "underperforming" — they are
  significantly losing, and they are 56 % of the sample by count.
* `ml_bg_system_f` (WR 28.3 %, t = −5.46) is the single strongest negative effect in the book and the
  clearest candidate to stop emitting rather than to retune.
* `luxalgo_filters` is the only large-N source that is not negative; it is also not positive in any
  testable sense. Treat it as the control, not the edge.
* What to keep scraping: the price/outcome feed itself is fine — the failure is signal quality, not data.
