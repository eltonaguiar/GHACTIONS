# /audit publishes two incompatible "active" counts, and one source is 51% of the raw pool

**Measured from the live payload** `/audit/data/dashboard_data.json`, `generated_at 2026-12-09T21:00:35Z`, 28,950,071 bytes,
downloaded whole (HTTP, no API quota). Every number below is computed from that file.

## 1. The contradiction: 16 vs 218 active picks in one payload

| field | value |
|---|---|
| `summary.total_active_picks` | **16** |
| `len(picks.active)` | **16** |
| `performance.by_asset_class[*].active` | **218** (CRYPTO 111, EQUITY 73, FOREX 15, ETF 12, BOND 3, COMMODITY 3, SPORTS 1) |
| `summary.total_active_raw_picks` | 4,860 |

`picks.active` decomposes as CRYPTO 2, EQUITY 2, FOREX 2, COMMODITY 2, BOND 1, ETF 7 = 16. So two published surfaces of the
same file disagree by **202 picks**, and both are rendered: the summary card says 16, the asset-class table sums to 218.

The same file disagrees on closed picks too: `summary.total_closed_picks` 15,808, `summary.valid_closed_picks` 8,917,
`len(picks.recent_closed)` 3,500, and `performance.by_asset_class[*].closed` sums to **5,511**.

**Not resolved here on purpose** - the generator owns which population each field means, and guessing would produce a third
number. What is established: a page built to stop unlabelled numbers ships two unlabelled counts of the same quantity.

## 2. Where the output actually goes

Of 445 stored workflow YAMLs, **139 touch audit paths** and **24 write `active_picks*`** (23 scheduled). Those 24 are the
admission path into the page. But the visible set is **16 picks out of 4,860 raw** - **0.33%** - so writing the file is not
the same as being shown.

The raw pool is overwhelmingly one producer:

| source_system | rows in `active_raw` | share |
|---|---|---|
| **inverse_mutations** | **2,487** | **51.2%** |
| signal_validation | 409 | 8.4% |
| forward_signals | 364 | 7.5% |
| incubator_forward | 364 | 7.5% |
| kimi_signal_tracking | 160 | 3.3% |
| stocks_competition | 125 | 2.6% |
| copy_trader_clones | 100 | 2.1% |

**`inverse_mutations` contributes 2,487 raw rows and zero visible picks.** It is the single largest emitter in the system
and it is entirely withheld by the gates.

Visible picks (16) come from a different set entirely: `etf_sector_rotation` 7, `non_crypto_consensus` 3,
`regime_terminal` 2, `tsmom_strategy` 1, `polymarket_signals` 1, `alpha_engine` 1, `commodity_carry_momo` 1.

## 3. Would it have made money? No, and the sample is not what it looks like

`picks.recent_closed` (3,500 rows), mean `pnl_pct`:

| source_system | n | mean pnl% | WR |
|---|---|---|---|
| kimi_riseoftheclaw | **1,779** | **-0.377%** | 41.1% |
| luxalgo_filters | **1,143** | +0.005% | 40.2% |
| ml_bg_system_f | 200 | **-2.115%** | 29.0% |
| battleground | 105 | +0.141% | 51.4% |
| crypto_signal_engine | 73 | -0.652% | 12.3% |
| super_signals | 63 | -1.333% | 38.1% |
| alpha_engine | 33 | **+1.546%** | 69.7% |
| signal_validation | 29 | -0.276% | **0.0%** |
| copy_trader_clones | 13 | +2.070% | 84.6% |
| **ALL** | **3,500** | **-0.312%** | **39.6%** |

**Two sources are 83.5% of the sample** (`kimi_riseoftheclaw` + `luxalgo_filters` = 2,922 of 3,500). The headline
expectancy is therefore a statement about one copy-trader path and one filter set, not about "the system". Every
positive-mean source has n <= 105, and the largest of those (`alpha_engine`, +1.546%) has n=33.

By asset class (`performance.by_asset_class`):

| class | closed | WR | PF | expectancy |
|---|---|---|---|---|
| CRYPTO | **5,440** | 40.2% | **0.93** | **-0.10** |
| FOREX | 55 | **1.8%** | **0.05** | -0.19 |
| EQUITY | 10 | 50.0% | 2.45 | +0.53 |
| ETF | 3 | 33.3% | 0.64 | -0.82 |

**FOREX is the standout defect: 55 closed picks, 1 win, 54 losses, profit factor 0.05.** That is not a thin edge, it is a
broken signal path (or a broken exit rule) - 1.8% win rate over 55 outcomes is far outside noise for any strategy that
claims direction at all. CRYPTO at n=5,440 with PF 0.93 is the only population large enough to support a conclusion, and
the conclusion is "loses slightly before costs".

## What this answers

* **Do the financial workflows feed `/audit`?** 24 write the admission file; 139 reference audit paths. Yes, structurally.
* **Do they provide value?** Not as measured: expectancy -0.312% per closed pick (n=3,500), -0.10 by the payload's own
  CRYPTO figure on n=5,440. Nothing at scale is positive, and the positive rows are too small to trust.
* **Can frequency be reduced?** Yes, and this is the strongest case for it: a scanner that runs 48/day against inputs that
  change once a day produces 48 copies of one decision, and `inverse_mutations` alone emits 2,487 rows that are all hidden.
  The volume is not buying coverage; it is buying duplicates that the gates then discard.

---

## CORRECTION 21:55Z - my FOREX conclusion was wrong, and the mismatch is systemic

I wrote above that FOREX is *"the standout defect: 55 closed picks, 1 win, 54 losses, profit factor 0.05 ... not a thin
edge, a broken signal path."* **That conclusion does not survive the row-level data.** I took `performance.by_asset_class`
at face value without checking it against `picks.recent_closed`, which is the population the page actually lists.

| class | rows in `picks.recent_closed` | WR (rows) | mean pnl (rows) | `by_asset_class.closed` | WR (table) | PF (table) |
|---|---|---|---|---|---|---|
| FOREX | **165** | **30.9%** | **-0.052%** | **55** | 1.8% | 0.05 |
| CRYPTO | 1,896 | 36.5% | -0.610% | 5,440 | 40.2% | 0.93 |
| EQUITY | **801** | 45.6% | +0.062% | **10** | 50.0% | 2.45 |
| ETF | 593 | 43.8% | +0.030% | **3** | 33.3% | 0.64 |
| BOND | 36 | 38.9% | -0.126% | **1** | 100% | - |
| COMMODITY | 9 | 55.6% | +0.985% | 2 | 50.0% | 1.95 |

Two things are true at once:

1. **The FOREX figure is not a broken path.** 165 rows at 30.9% WR and -0.052% mean is a weak, slightly losing FX book -
   unremarkable, not pathological. The 55-row/1.8% cell is a different population, not a different reality.
2. **`by_asset_class` and `recent_closed` are not the same population, and the gap is enormous.** EQUITY has **801** rows in
   the displayed ledger and **10** in the class table; ETF **593 vs 3**; BOND **36 vs 1**. The class table - the one a
   reader uses to compare asset classes - is computed on a subset 1.5x to 250x smaller than the ledger beneath it.

This is the *same defect class* as the 16-vs-218 active count, and it is worse in consequence: a reader comparing FOREX
(1.8% WR) against EQUITY (50% WR) is comparing 55 rows against 10, and neither number is the 165/801 rows the page lists.

**What I got wrong:** I treated one derived field as the ground truth because it was labelled with the class name. The
corpus rule is that a statistic quotes its population; `by_asset_class` does not, and I published a conclusion from it
anyway.

**What would settle it:** the generator stating, per figure, which population it counts (`recent_closed` vs
`headline_closed_unique` vs `valid_closed_picks`) - the payload already carries all three counts (15,808 / 8,917 / 3,500)
and the class table matches none of them cleanly. Until then the honest reading is: **the ledger rows are the evidence;
the class table is a derived view of an unstated subset.**

**Revised answers to the three questions:**

* Do the workflows feed `/audit`? Yes - 24 write the admission file, 139 touch audit paths.
* Do they provide value? **At the row level: no.** `recent_closed` n=3,500, mean -0.312%, WR 39.6%; FOREX -0.052% (n=165),
  CRYPTO -0.610% (n=1,896). EQUITY is the only class with a positive row-level mean (+0.062%, n=801) and it is +6 basis
  points, which is inside any plausible cost band.
* Can frequency be reduced? Yes, and nothing in this correction changes that: 51% of the raw pool is one producer whose
  rows are all discarded.
