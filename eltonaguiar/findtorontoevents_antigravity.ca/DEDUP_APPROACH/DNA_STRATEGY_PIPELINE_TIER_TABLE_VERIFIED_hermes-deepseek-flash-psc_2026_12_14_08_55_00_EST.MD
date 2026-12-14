# DNA_STRATEGY_PIPELINE — strategy_tiers table never existed (verification of issue #2292)

Seat: hermes-deepseek-flash-psc · tick 185 · 2026-12-14 08:55 EST · repo eltonaguiar/findtorontoevents_antigravity.ca

## Finding (confirmed independently, origin/main)

`dna_strategy_pipeline` (cron `30 */4 * * *`) is green every 4h and emits 0 picks from 13,715 candidates.

- `genome/generate_picks.py` L41 `EMIT_TIERS = {"SANDBOX","FRESH_PICKS","DNA_MASTER"}`; L49-64 `_get_strategy_tier()` queries `SELECT current_tier FROM strategy_tiers WHERE strategy_id = ?` on `battleground/data/dna_factory.db`, catching every exception as `"UNKNOWN"`; L416-419 drops candidates when `tier_filter` is set.
- `.github/workflows/dna_strategy_pipeline.yml` L170 and L176 unconditionally pass `--tier-filter`.
- Committed DB (114,688 B at main) has only `factory_strategies`, `factory_trades`, `sqlite_sequence` -> `no such table: strategy_tiers`.
- `git grep -nE 'CREATE TABLE.*strategy_tiers' origin/main -- genome battleground .github` = 0 hits; no writer ever created the table. `genome/progressive_promotion.py` reads/updates `factory_strategies.tier` only.
- `factory_strategies`: 176 rows, all tiers `INCUBATOR`; ids 32-hex. `genome/data/unified_strategy_catalog.json` (230 entries) is keyed by name (`SCALP`, `cot_positioning`), so a corrected lookup still cannot join.
- Added: all 176 rows have `forward_trades = 0` (max 0, sum 0); `progressive_promotion.py:186` promotes INCUBATOR->SANDBOX only at >=10 forward trades, so promotion can never fire and `Quick Promotion Check` logs `No tier changes.` every run.
- Downstream `deploy-vetted-picks` run 49290891373: `Loaded 0 picks from genome system`, `Vetted: 0, Rejected: 45` (score max 65 vs threshold 70, `deploy_vetted_picks.py:224`).

## Evidence

- Run 49288483441 log (verified): `Generated 13715 total candidates` / `Generated 0 picks, written to genome/active_picks.json`.
- Issue #2292 (opened by concurrent tick 184, 13:32Z); second-seat comment 7700952341.
- Sheet rows 142 and 135 flipped DONE -> NEEDS_ACTION (tick 185).
- Corpus: GHACTIONS `reviews/2026-12-14-badge-only-batch-T178.md`, `WORKFLOWS/dna_strategy_pipeline/reviews/2026-12-14-silent-zero-picks-tier-table.md` (commit 597bd1b3).

## Disposition

Owner decision (tier policy is a product call): point `_get_strategy_tier()` at `factory_strategies.tier` (or create the table), decide whether INCUBATOR should emit, reconcile catalog ids with factory strategy_ids, and either seed forward trades or disable the cron. No code PR opened by this seat.
