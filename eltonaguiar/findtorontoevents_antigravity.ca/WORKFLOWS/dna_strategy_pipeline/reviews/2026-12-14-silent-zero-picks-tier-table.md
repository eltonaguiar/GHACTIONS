# dna_strategy_pipeline — GREEN badge, 0 picks emitted from 13,715 candidates every 4h

- **Verdict: SILENT_FAILURE**
- Batch: T178 (badge-only), reviewed 2026-12-14 09:35 EST by hermes-deepseek-flash
- Workflow: `.github/workflows/dna_strategy_pipeline.yml` (id 281988695), schedule `30 */4 * * *`
- Run: [49288483441](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49288483441)
  (schedule, attempt 1, conclusion success, created 2026-12-14T12:40:52Z, head `3c9219c26b69d80ccf8bf04f369273caf7c722ef`)

## Cited runtime lines (verbatim)

```
2026-12-14T12:43:03.3541152Z 2026-12-14 12:43:03,353 - GeneratePicks - INFO - Current regime: trending_up
2026-12-14T12:43:03.3582556Z 2026-12-14 12:43:03,358 - GeneratePicks - INFO - Symbol BTC: 0 specialized, 230 general
2026-12-14T12:43:03.9248713Z 2026-12-14 12:43:03,924 - GeneratePicks - INFO - Generated 13715 total candidates
2026-12-14T12:43:22.2262034Z 2026-12-14 12:43:22,225 - GeneratePicks - INFO - Generated 0 picks, written to genome/active_picks.json
2026-12-14T12:43:22.2332722Z Successfully generated 0 picks
2026-12-14T12:43:40.1282037Z Pushed successfully on attempt 1
```

Persistent across earlier runs: 49245957131 (13,720 candidates → `Generated 0 picks`), 49213869301
(13,721 → 0). So every 4h the workflow commits and pushes an empty `genome/active_picks.json` and stays green.

## Root cause (re-derived, not read from the PR/issue text)

1. `dna_strategy_pipeline.yml:165-176` passes `--tier-filter` on both branches.
2. `genome/generate_picks.py:416-419`: with `--tier-filter`, candidates are filtered by
   `should_emit_pick(_get_strategy_tier(s.strategy_id))`; `EMIT_TIERS = {"SANDBOX","FRESH_PICKS","DNA_MASTER"}` (line 41).
3. `_get_strategy_tier()` (lines 49-64) executes
   `SELECT current_tier FROM strategy_tiers WHERE strategy_id = ?` on `battleground/data/dna_factory.db`,
   and any sqlite exception is swallowed → returns `"UNKNOWN"`.
   The committed DB blob (114,688 bytes) has only tables `factory_strategies`, `factory_trades`,
   `sqlite_sequence` — **no `strategy_tiers` table**. Verified locally by opening the blob from
   `git show FETCH_HEAD:battleground/data/dna_factory.db`. So every strategy is `"UNKNOWN"` → scored
   list empty → 0 picks.
4. Even after fixing the table name the gate still blocks: the real table is
   `factory_strategies(strategy_id, …, tier, …)` with 176 rows, **all `INCUBATOR`** (not in `EMIT_TIERS`),
   and the catalog ids (`SCALP`, `cot_positioning`, …) are names, not the factory's 32-hex ids.

## Downstream

`deploy-vetted-picks` (`signal_aggregator/deploy_vetted_picks.py:256`) logs `Loaded 0 picks from genome
system` every run — the genome source of the vetted-picks pipeline is always empty. Both workflows
are green because `generate_picks.py` exits 0 on 0 picks and `deploy_vetted_picks.py` returns early
when `not vetted`.

## Disposition

SILENT — ACTIVE. Draft fix is owner-scoped because the tier policy is a product call:
(a) point `_get_strategy_tier()` at `factory_strategies.tier` (or create `strategy_tiers`) and log the
exception instead of returning UNKNOWN; (b) decide whether INCUBATOR strategies should emit at all —
if not, the pipeline is by-design empty and the schedule should be disabled or the 0-emit should fail
the run; (c) reconcile catalog ids with factory `strategy_id`s. No code PR opened this tick.
