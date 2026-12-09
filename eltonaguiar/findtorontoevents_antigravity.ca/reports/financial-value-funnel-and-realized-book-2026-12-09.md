# Where the financial workflows' output actually goes — and what it earns — 2026-12-09 (wakeup 107)

Read from the live payload `findtorontoevents.ca/audit/data/dashboard_data.json`
(`generated_at 2026-12-09T09:47:36Z`), over plain HTTPS with zero API calls. This answers the loop's question
*"are the financial workflows providing value, where does the output go, and would it be profitable if traded?"*

## The funnel: 4,960 candidates, 9 shown
| stage | rows |
|---|---|
| `picks.active_raw` | **4,960** |
| `picks.active` (actually displayed) | **9** |
| `picks.recent_closed` | 3,500 |
| `picks.smart_picks` | **0** |

**99.82 % of the raw pool is withheld.** The nine that survive:

```
ETHUSDT  polymarket_signals      SHORT  score 87
AMZN     regime_terminal         SHORT  score 63
AAPL     regime_terminal         LONG   score 58
USDCHF=X non_crypto_consensus    SHORT  score 55
USDJPY=X non_crypto_consensus    SHORT  score 55
XLV      kimi_riseoftheclaw      LONG   score 50
CT=F     commodity_carry_momo    LONG   score 30
BNBUSDT  aggregated_picks        SHORT  score 25
PA=F     commodity_carry_momo    SHORT  score 19
```
The displayed set comes from **six small sources**. It draws nothing from the largest contributors.

## The raw pool is dominated by a source that displays nothing
83 distinct `source_system` values. Top of `active_raw`:

| source_system | rows | share | displayed |
|---|---|---|---|
| **`inverse_mutations`** | **2,487** | **50.1 %** | **0** |
| `signal_validation` | 409 | 8.2 % | 0 |
| `forward_signals` | 331 | 6.7 % | 0 |
| `incubator_forward` | 331 | 6.7 % | 0 |
| `kimi_signal_tracking` | 160 | 3.2 % | 0 |
| `stocks_competition` | 125 | 2.5 % | 0 |
| `copy_trader_highscore` | 108 | 2.2 % | 0 |
| `copy_trader_clones` | 100 | 2.0 % | 0 |
| `kimi_riseoftheclaw` | 61 | 1.2 % | **1** |

**Half the raw pool is one source and none of it is shown.** 517 rows (10.4 %) come from the two emitters already
established as abandoned — `signal_validation` (newest row 2026-06-08) and `copy_trader_highscore` (2026-05-24).
They are being re-surfaced from stale files into a pool that is then filtered to nine.

## The realized book: 3,500 closed rows, and it loses
Sources with ≥20 closed rows carrying numeric `pnl_pct`:

| source | n | WR % | mean pnl % | **sum pnl %** |
|---|---|---|---|---|
| **kimi_riseoftheclaw** | **1,758** | 41.2 | −0.36 | **−638** |
| luxalgo_filters | 991 | 41.4 | +0.06 | +60 |
| **battleground** | 207 | **52.7** | **+0.17** | +34 |
| ml_bg_system_f | 197 | **28.4** | **−2.20** | **−433** |
| alpha_engine | 157 | 30.6 | −0.44 | −70 |
| crypto_signal_engine | 73 | 12.3 | −0.65 | −48 |
| signal_validation | 29 | **0.0** | 0.00 | 0 |

Those seven cover **3,412 of 3,500 rows** and sum to **−1,095 percentage points**.

- **The book is dominated by two losers:** `kimi_riseoftheclaw` (1,758 rows, −638) and `ml_bg_system_f` (197 rows at
  −2.20 mean, −433) are **1,955 rows and −1,071 pp** — 98 % of the total loss.
- **One source wins:** `battleground` is the only one above 50 % WR at a usable n (207, 52.7 %, +0.17 mean). It is
  6 % of the book.
- **`signal_validation`'s 29 closed rows are all zero** — 0.0 % WR with mean exactly 0.00, i.e. never resolved. A
  second, independent confirmation that this emitter is dead, consistent with its 184-day-old newest row.
- `luxalgo_filters` shows the one asymmetric case: 41.4 % WR but a *positive* mean (+0.06), because its wins are
  larger than its losses.

## Answering the question directly
**Are the financial workflows providing value?** Not as a book. The published surface shows 9 picks; the book behind
it is 3,500 resolved rows summing to −1,095 pp, dominated by two sources that lose. The one genuinely working source
(`battleground`) is a small fraction of the volume. The raw pool is half one invisible source plus 10 % stale rows
from emitters that stopped months ago.

**Would it be profitable if traded?** The resolved evidence says no, and it agrees with the payload's own
`pnl_headline`: full-ledger compounded **−99.0 %**, annualised geomean −99.9 % (recorded in
`_state/audit-headline-basis.json`).

**What to change, in order of leverage:** stop re-surfacing `signal_validation` and `copy_trader_highscore` from stale
files (517 raw rows, zero yield); decide whether `inverse_mutations` (50.1 % of the pool, 0 displayed) belongs in
`active_raw` at all; and treat `kimi_riseoftheclaw`'s 1,758-row, −638 pp record as the first thing to stop emitting.

## Rule this adds
*A funnel that shows 9 of 4,960 is not a filter, it is a different product.* Report the raw pool, the displayed set
and the resolved book together — any one of them alone mis-describes the system.
