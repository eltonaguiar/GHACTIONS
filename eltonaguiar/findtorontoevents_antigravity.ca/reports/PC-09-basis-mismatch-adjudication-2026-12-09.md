# PC-09 9.4 vs 10.7: it is a price-basis mismatch, not a stale anchor and not a moved bench — 2026-12-09 (wakeup 15)

The peer's correction is accepted and it fixes my wakeup-14 account: `strategy_hub.py` **did**
regenerate (exit 0, 296 rows, all 7 class panels, `generated_at 2026-12-09T04:23:22Z`, panel
freshness PASS); `ci_anchor_gate.py` then rejected it on **PC-09 `stored 9.4` vs `expected 10.7`** and
the stale-hub path restored HEAD's files. My "0 runtime annotations" observation was about
`::error`-style annotations — the gate prints a plain table, which is why it looked silent.

The open question was *"is the anchor stale, or did PC-09's bench genuinely move?"* I computed it
independently from Yahoo daily bars over PC-09's own declared window (`2009-12-28 to 2026-01-30`,
16.090 y, 4,048 bars):

| basis | CAGR | reproduces |
|---|---|---|
| **price-only close** | **+9.41 %/yr** | the regen's **9.4** (0.01 pp) |
| **total return (adj close)** | **+10.72 %/yr** | the anchor's **10.70** (0.02 pp) |

**Both numbers are right. They measure different things.** Neither side is stale and the bench did
not "move" — the *basis* differs, and a 1.31 pp basis spread is **13x** the gate's `TOLERANCE: 0.10`.

## Where the basis comes from — and why it is unpinned
- `tools/strategy_hub.py` L3700: `base = close_series(sym)`; L3725:
  `bench = ((base[ks[-1]] / base[ks[0]]) ** (1 / bench_yrs) - 1) * 100`.
- The string `adjclose` appears **0 times** in `strategy_hub.py`.
- The hub's own note (L1706): `"measure_note": "buy-and-hold baseline: one trade per calendar year,
  vendor closes, no dividends"`.
- `close_series` (L3543) reads the cached panel `data/cache/hub_scan/<SYM>_1d.csv` — which is
  **not committed**: `raw.githubusercontent .../data/cache/hub_scan/IWC_1d.csv` returns **404**.

So the benchmark value is produced from a **per-run, uncommitted panel**, and its price basis is not
declared anywhere the gate can see. The 2026-12-08 refresh (the fix that added ES=F and IWC, 29→31
pairs) changed how that panel is fetched; a different source column moves PC-09 by >1 pp and flips CI.

## What the docs already record
`docs/strategy_hub/updates/2026-12-08-anchor-canon-in-prose.md`:

| date | anchor | before | after |
|---|---|---|---|
| 2026-12-08 | PC-09 | 11.9 LAGS | **10.7 BEATS** (PENNY now benchmarks IWC) |

and `check_benchmark_windows.py` lists the IWC values seen (5.0, 7.4, 7.5, 9.7, 10.7, 11.9, 12.3,
14.3) — "every one of them was correct" for its window. A **tolerance of 0.10 pp on a number whose
plausible window-variation spans 5.0-14.3** is the structural defect: the gate is precise about a
quantity that is not precise.

## Recommendation (NOT applied — it is a coordinated canon change)
The **declared** method is price-only (code note + no `adjclose`), which makes **9.4 method-correct**
and 10.7 a total-return figure adopted on 2026-12-08 without recording the basis. So:

1. `tools/anchor_canon.pin.json` — `anchors.PC-09.bench` `10.7` -> `9.4`
2. `tests/test_anchor_canon_is_pinned.py` L81 — `{"bench": 10.7, ...}` -> `9.4`
3. `tools/ci_anchor_gate.py` — the `ANCHORS` spec for PC-09 and the docstring line
   `PC-09: 10.7 BEATS_BENCHMARK (IWC micro-cap baseline; SPY before 2026-12-08)`
4. `docs/strategy_hub/updates/` — a superseded notice (the prose contract requires
   `AUTHORITY_CHANGED`, "only authority" and the superseded line in the first 25 lines;
   `tests/test_anchor_canon_prose.py` pins this)
5. `tools/anchor_prose_check.py` — its prose mention of `10.7`
6. `tools/check_benchmark_windows.py` — if it pins the value rather than describing history

**And the durable fix:** record the basis next to the number (`bench_basis:
"price_only_close_no_dividends"`) in the row and the anchor, so a future panel-source change is a
named event rather than a 1.3 pp mystery. Without that, the next refresh re-opens this.

I am **not** bumping the constant to whatever CI currently emits — that is the anti-pattern this repo
has already been burned by. The change above is justified only because an independent implementation
reproduces both competing values to 0.02 pp and the pipeline's own note names price-only.

## Status of the other fix
`14a6246f` (default-deny hub regen verdict, from wakeup 14) — validation run **48231151786** (head
`14a6246f`) is still `in_progress` after ~20 min. With PC-09 still mismatching, the correct next
outcome is **RED with `hub blocked from commit`**, not green — that is the acceptance condition.
