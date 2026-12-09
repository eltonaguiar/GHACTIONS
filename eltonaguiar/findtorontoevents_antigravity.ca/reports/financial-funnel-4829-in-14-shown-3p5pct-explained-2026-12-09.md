# Where the financial workflows' output actually goes: 4,829 in, 14 shown, 3.5% explained — 2026-12-09 (wakeup 65)

Source: the live `/audit` payload as served (`dashboard_data.json`, 29,598,157 B,
`generated_at 2026-12-09T01:25:03Z`), read from its own `picks.active_raw` and `picks.active` arrays.
No workflow YAML was consulted for this; the payload describes its own funnel.

## The funnel
| stage | rows |
|---|---|
| `active_raw` (every candidate the emitters produced) | 4,829 |
| `_auto_expired` truthy | **3,451 (71.5%)** |
| live candidates | 1,378 |
| `picks.active` (what the page shows) | **14** |

Survival from live candidate to display: **1.0%**. Survival from raw: 0.3%.

## The biggest emitter is not being gated out — it is emitting stale rows
| source | raw | expired | live | expired % |
|---|---|---|---|---|
| **inverse_mutations** | **2,487** | **2,471** | **16** | **99.4%** |
| signal_validation | 409 | 409 | 0 | 100.0% |
| forward_signals | 340 | 0 | 340 | 0.0% |
| incubator_forward | 340 | 0 | 340 | 0.0% |
| kimi_signal_tracking | 158 | 135 | 23 | 85.4% |
| stocks_competition | 125 | 124 | 1 | 99.2% |
| copy_trader_highscore | 108 | 108 | 0 | 100.0% |
| copy_trader_clones | 100 | 0 | 100 | 0.0% |

`inverse_mutations` is **52% of all candidate volume** and 99.4% of what it emits is already expired when
the payload is built. That is not a quality gate doing its job; it is an emitter whose output arrives dead.
Two sources — `signal_validation` (409) and `copy_trader_highscore` (108) — are **100% expired**, i.e.
they contribute nothing to the live board at all.

## The real rejections are elsewhere, and they are almost unannotated
`forward_signals` (340) and `incubator_forward` (340) are **0% expired and 100% unshown** — 680 live
candidates, all CRYPTO, that never reach the page. Their `trust_tier` is `None` on 644 and `WATCH` on 36,
and `verification_state` is empty on all 680: they fail a class-level trust rule rather than a per-row one.

**Only 170 of 4,829 raw rows (3.5%) carry any explicit reject signal** (`_below_gate`,
`_visibility_floor`, `_hf_quality_gate_reason`, `_emitter_registry_gate`, `_smart_reject_reasons`).
For the other 96.5%, the payload records no reason at all. A reader asking "why is this pick not on the
board" cannot answer it from the published artifact.

## One live row is 264 days old
Among the 1,378 live candidates: median `age_hours` **16.4**, max **6,349.6 h = 264 days**. A row the
payload considers live has been sitting there since roughly March 2026.

## What this means for the question "are the financial workflows providing value?"
**Where the output goes, measured:** every emitter's output lands in `picks.active_raw` inside
`dashboard_data.json`, which the dashboard generator FTPs to the three live surfaces. The page then
displays 14 rows. So the chain is real and connected — but the terminal step passes 1% of live candidates.

**Is it profitable if traded?** The payload cannot answer that and neither can the workflow audit. The
repo's own research record says no: `final_v5` through four peer-review rounds found **0 of 23 hypotheses**
surviving out-of-sample, effective-N, capital and execution gates, with all nine classes
`sizing_allowed: false`. A 14-row board with forward WRs of 42.9 (CRYPTO), 0 (FOREX), 52.3 (one ETF) and
100 on two BOND rows with no sample is consistent with that verdict, not evidence against it.

**What is worth doing, concretely:**
1. **Stop emitting expired rows.** 3,451 of 4,829 raw rows are dead weight in a **29.6 MB** payload that
   every page load downloads to display 14 picks. `inverse_mutations` alone is 2,471 of them.
2. **Investigate the two 100%-expired emitters** (`signal_validation`, `copy_trader_highscore`) — either
   their expiry stamp is wrong or they are emitting history, and both make their runs worthless.
3. **Annotate the drop, or drop the rows.** If 96.5% of the pool is excluded for a reason the artifact
   does not record, the board cannot be audited from outside.
4. **Find the 264-day-old live row.** One record is not an expiry bug, it is a missing expiry path.

## Method note — and a correction I made mid-analysis
My first pass read `_gate_passed` across `active_raw` and reported "0 of 4,829 passed the gate, 0.3%
survival" — which framed 4,829 rows as *gate rejections*. That is wrong: `_auto_expired` is truthy on
3,451 of them, and `_gate_passed` is present-but-false on every raw row while truthy on 10 of the 14
shown rows, so the flag does not mean the same thing in the two arrays. The funnel above splits expired
from live first and only then talks about display.
