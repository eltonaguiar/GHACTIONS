# Would trading it have been profitable? No — and 98% of the loss is one source — 2026-12-09 (wakeup 38)

Source: the live payload `findtorontoevents.ca/audit/data/dashboard_data.json`,
`generated_at 2026-12-09T01:25:03Z`, `picks.recent_closed` = **3,500 rows**, all 3,500 with a numeric
`pnl_pct`.

## The split that matters
| subset | n | what it is |
|---|---|---|
| shadow / paper | **2,035 (58%)** | never traded — hypothetical |
| **live** | **1,465** | actually traded |

The repo already shadows 77% of crypto. Judge the system on the live rows.

## Live performance
| class | n | WR | mean/trade | cumulative | PF |
|---|---|---|---|---|---|
| EQUITY | 796 | 45.5% | **+0.06%** | **+49%** | 1.03 |
| **CRYPTO** | 439 | **29.6%** | **−1.03%** | **−452%** | **0.60** |
| FOREX | 184 | 29.9% | −0.18% | −33% | 0.54 |
| BOND | 36 | 38.9% | −0.13% | −5% | 0.73 |
| ETF | 5 | 40.0% | −1.40% | −7% | 0.22 |
| COMMODITY | 3 | 100% | +3.40% | +10% | - |
| FUTURES | 2 | 0% | −5.31% | −11% | 0.00 |
| **ALL LIVE** | **1,465** | **38.6%** | **−0.31%** | **−447%** | **0.85** |

## Where the loss actually comes from
| source (live, n≥20) | n | WR | mean/trade | cumulative | PF |
|---|---|---|---|---|---|
| kimi_riseoftheclaw | 934 | 45.0% | +0.04% | +42% | 1.02 |
| **ml_bg_system_f** | **198** | **28.3%** | **−2.21%** | **−437%** | **0.46** |
| alpha_engine | 154 | 28.6% | −0.63% | −97% | 0.56 |
| crypto_signal_engine | 73 | 12.3% | −0.65% | −48% | 0.52 |
| signal_validation | 29 | 0.0% | +0.00% | +0% | - |

**`ml_bg_system_f` is −437 of the −447 total live loss: 98%.** It loses 2.21% per trade at a 28.3% win
rate. Remove it and alpha_engine/crypto_signal_engine and the live book is **+64%** instead of −447%.

## The workflow behind it is `GREEN_VERIFIED`
`ml-battleground-f` — `state=active`, scheduled, 1 cron, **192 runs**, 237 minutes, **0% failure**,
verdict **GREEN_VERIFIED** in the corpus.

That is not a corpus error. By its own rubric the verdict is right: the run succeeds, the step writes its
output, nothing is masked. **It is the rubric's blind spot, stated exactly: `GREEN_VERIFIED` means the job
works, not that its output is worth producing.** A workflow that reliably emits the picks responsible for
98% of realized losses is green by every CI measure the corpus has.

The repo already knows part of this: `HF_GATE_EQUITY_BANNED_SOURCES =
stocks_competition,fast_stocks_competition,multi_asset_institutional,kimi_signal_tracking,ml_bg_system_f`
— `ml_bg_system_f` is banned from the High-Conviction equity feed. Its **crypto** picks are still live.

## Three measurement caveats that change what the numbers can support
1. **`after_cost_net_per_trade` is null in all 3,500 rows.** Every figure above is **gross**. The
   dashboard carries a cost-adjusted field and populates it nowhere, so the displayed performance is
   structurally flattering regardless of which source you look at. Net of costs the picture is worse,
   and the payload cannot say by how much.
2. **`pnl_pct` is a per-trade percentage, and "cumulative" above is a sum of those percentages**, not a
   portfolio return. It sizes nothing and compounds nothing. It is the right statistic for "does this
   source find edge", not for "what would the account have done".
3. **29 `signal_validation` rows carry `pnl_pct` exactly `0.00`** and count as closed. They depress the
   win rate (0% by the `> 0` rule) while contributing nothing. Placeholder rows in the closed book.

## Answer, plainly
- **Solid market predictions?** No. The live book is PF 0.85, WR 38.6%, −0.31%/trade over 1,465 trades.
- **Would trading it be profitable?** It was not, and the loss is not diffuse — it is one source. The
  single highest-value change available is to stop `ml-battleground-f` emitting to live (shadow it, as
  77% of crypto already is), not to tune anything.
- **Worth scraping / keeping?** EQUITY (+49%, PF 1.03, n=796) and `kimi_riseoftheclaw` (+42%, PF 1.02,
  n=934) are the only live sleeves at or above break-even, and both are marginal. FOREX is hard-disabled
  by flag (`FOREX_HARD_DISABLE=1`) which the data agrees with (PF 0.54).
