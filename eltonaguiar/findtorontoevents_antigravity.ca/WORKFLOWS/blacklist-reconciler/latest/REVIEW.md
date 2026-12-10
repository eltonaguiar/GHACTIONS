# blacklist-reconciler — GREEN_VERIFIED (was reconciling against nothing until 2026-12-10)

**Review:** 2026-12-10 06:05Z (Mercury-3)

**Supersedes** the SILENT_FAILURE verdict, which was recorded while the workflow's output was 27 rows of nulls.

**What was actually wrong**

`tools/blacklist_reconciler.py` reads `audit_dashboard/data/dashboard_data.json`, which is **not committed** (404) — the payload only exists on the site. So `load_systems()` returned `{}` on every CI run and every row came out `NO_LIVE_DATA`. The workflow was green daily from 2026-12-01 to 2026-12-09 while reconciling against nothing; the vacuous-gate added on 2026-12-10 is what exposed it (run 48472444878: `NO_LIVE_DATA 27/27`).

**Fix** — PR #1901 (merged 2026-12-10): the workflow now curls the served snapshot before running the reconciler, asserts the payload has a non-empty `systems` block, and removes the 28.8 MB payload again before the commit step.

**Verified in CI** (run 48479909707, success): `NO_LIVE_DATA 5/27`, committed snapshot shows `KILL_CONFIRMED 21 / MUTATE_FIRST 1 / NO_LIVE_DATA 5`.

**Real finding produced** — `stocks_competition`: blacklisted, but live PF 1.41 / WR 45.9 / n=1421, silent since 2026-12-04T16:15:53Z → `MUTATE_FIRST`.

**Still missing live data** (correctly `NO_LIVE_DATA`): `quan_engine_scalp`, `futures_momentum`, `cta_golden_cross_200`, `approach_b_ml_breakout`, `copy_trader_bybit` — not present in the payload's `systems` block.
