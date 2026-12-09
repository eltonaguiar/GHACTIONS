# The "active" pool is 93 % undated or ancient — 2026-12-09 (wakeup 112)

Measured on the live payload (`generated_at 2026-12-09T09:47:36Z`), `picks.active_raw` = **4,960 rows**.
This is the pool the `/audit` page calls *active*, of which it displays **9**.

## Half the pool cannot even state its age
**2,234 of 4,960 rows (45 %) carry a timestamp. 2,726 rows (55 %) carry none.**

The single largest source is the one with no dates at all:
| source_system | rows | share | median age |
|---|---|---|---|
| **inverse_mutations** | **2,487** | **50.1 %** | **no timestamp on any row** |
| goldmine_stocks | 39 | 0.8 % | no timestamp on any row |

`inverse_mutations` is emitted by `alpha_engine/inverse_loser_mutations.py` and read by `production_scanner.py`.

## Of the rows that do have dates, 43.8 % are older than a week and 38.4 % older than six months
| age cut | rows | share of dated | share of whole pool |
|---|---|---|---|
| > 1 d | 1,476 | 66.1 % | 29.8 % |
| > 7 d | 979 | 43.8 % | 19.7 % |
| > 30 d | 971 | 43.5 % | 19.6 % |
| > 90 d | 940 | 42.1 % | 19.0 % |
| **> 180 d** | **858** | **38.4 %** | **17.3 %** |

Worst offenders by median age: `trusted_genome` 270.3 d, `copy_trader_clones` 265.0 d, `copy_trader_highscore`
234.3 d, `signal_validation` 226.7 d, `kimi_signal_tracking` 157.8 d, `alpha_engine_fast` 96.8 d,
`stocks_competition` 95.9 d.

Fresh (<7 d, dated): `multi_asset_copytrader` 0.2 d, `mape_evolver` 0.2, `super_signals` 0.2,
`dna_winner_picks` 0.3, `ueps` 0.3, `forward_signals` 1.0, `incubator_forward` 1.0.

## What this means
**Only 1,255 rows — 25.3 % of the pool — are both dated and within a week.** Everything the page calls "active"
beyond that is either undatable or older than six months. The display gate shows 9, and after this measurement that
looks less like an over-tight filter and more like the only defensible response to the input.

Three now-established facts, in one place:
1. **4,960 raw → 9 displayed**, 99.82 % withheld (`_state/financial-value-funnel-2026-12-09.json`)
2. **3,412 resolved rows sum to −1,095 pp**, two sources carrying 98 % of the loss (`_state/financial-value-funnel`)
3. **93 % of the raw pool is undated or >180 d** (this file)

## Leverage, in order
1. **Stamp or drop `inverse_mutations`.** 2,487 rows (50.1 %) with no timestamp at all is a data-hygiene defect
   before it is a strategy question — nothing downstream can age what has no date.
2. **Stop re-surfacing the abandoned emitters** (`signal_validation` 226.7 d, `copy_trader_highscore` 234.3 d,
   `copy_trader_clones` 265.0 d, `trusted_genome` 270.3 d) — 700+ rows, none of them a live position.
3. **Keep what is fresh**: `forward_signals`, `incubator_forward`, `dna_winner_picks`, `multi_asset_copytrader`,
   `mape_evolver`, `super_signals`, `ueps` all resolve inside a day.

## Rule this adds
*"Active" is a claim about time.* A pool is not active because a row exists in it; it is active when the row can
prove it is recent. Report the dated share beside the row count — **4,960 rows / 2,234 dated** is a different
number from 4,960, and only the second one can be audited.
