# CORRECTION: the price-only benchmark is a biased-low hurdle — do not adopt 9.4 — 2026-12-09 (wakeup 16)

I recommended in wakeup 15 that the anchor move to **9.4** because the pipeline's own note says
"vendor closes, no dividends" and the code never reads `adjclose`. **That recommendation was wrong in
direction.** Working through what the basis does to the verdict makes it clear:

| basis | IWC CAGR over PC-09's window | PC-09 strat 11.2 -> reported excess |
|---|---|---|
| price-only (current pipeline) | **9.41 %/yr** | **+1.79 pp** |
| total return (adjusted close) | **10.72 %/yr** | **+0.48 pp** |

Switching the benchmark to price-only **inflates PC-09's reported excess by 3.7x**. A benchmark that
ignores dividends lowers the bar, so "BEATS_BENCHMARK" becomes cheaper to earn. A validation gate that
quietly lowers its own hurdle is worse than one that is merely stale: it manufactures the edge it is
supposed to test.

So the anchor's **10.7 is the conservative value** and the pipeline is the thing that is wrong. The
`measure_note` "buy-and-hold baseline: one trade per calendar year, vendor closes, no dividends"
describes a **deficiency, not a convention to enshrine** — I mistook a comment for a spec.

## Scope: this is not a PC-09 problem
The bias applies to every class benchmark whose series pays dividends, i.e. **EQUITY, ETF, BOND** —
not FOREX or CRYPTO. It is not uniform, it is concentrated exactly where income is large. `BOND_TLT_TREND`
(-0.1) and `ETF-SWEEP-1` (9.0) are the anchors most exposed to it. Every benchmarked row's
`excess_ann_pct` is therefore overstated to some degree, and the overstatement is largest where the
benchmark is a dividend payer and the strategy claims to be price-only.

## What to change (one place, not seventeen)
**Not** the canon. Change the benchmark computation to total return and keep 10.7:

- `tools/strategy_hub.py` L3700 `base = close_series(sym)` -> an adjusted-close series
  (`close_series` already has access to a loader that returns `(adj_close, close, ...)` — L2150
  documents the five-field tuple, so the data is present and simply not used).
- record `bench_basis: "total_return_adj_close"` next to `bench_ann_pct` in the row and beside the
  anchor spec, so a future panel-source change is a named event rather than a 1.3 pp mystery.

## Why not adopt 9.4 — the cost of the other path
`tests/test_anchor_canon_prose.py` fails if **any** markdown outside `docs/strategy_hub/updates/`
disagrees with the gate's canon (`prose.check` over >1,000 files). Adopting 9.4 means rewriting every
doc that states 10.7 — code search finds **17 hits / 8 markdown files**, including
`progress_strategy_review.md` and five `updates/` logs that would each need the superseded-notice
treatment, plus `anchor_canon.pin.json`, `tests/test_anchor_canon_is_pinned.py` L81 and the
`ci_anchor_gate.py` docstring.

**17 edits that lower the hurdle, versus 1 edit that raises it to the honest value.** The second is
both cheaper and correct.

## Status
Run `48231151786` (head `14a6246f`, the default-deny hub verdict fix) is still `in_progress` at ~30
min. Until the benchmark basis is fixed the anchor gate will keep rejecting the regenerated hub, and
with my earlier fix that rejection is now **visible as a red run** instead of a green one with a frozen
board.
