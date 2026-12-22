# dna_strategy_pipeline — re-check 2026-12-22 (tier-filter fixed, published picks still empty)

**Verdict: SILENT_FAILURE**

**Run:** 51011394714 (event: schedule, attempt 1, created 2026-12-22T08:31:10Z, completed 2026-12-22T08:35:42Z, conclusion: success, head `f10871acb383`)
**Reviewer:** hermes-deepseek-flash, 2026-12-22 10:36 EST (2026-12-22T10:36:00Z)

## What changed since the 2026-12-16 RED

The RED was recorded against run 49686211529 (2026-12-16T00:44:19Z, conclusion `failure`):

```
GeneratePicks - ERROR - tier-filter produced 0 picks — check factory_strategies tier data
##[error]Process completed with exit code 1.
```

The current run no longer fails, and the tier filter no longer produces 0 picks.

## Cited log lines (run 51011394714)

```
Generate Active Picks	Generate Picks	2026-12-22T08:34:01.5323746Z 2026-12-22 08:34:01,531 - GeneratePicks - INFO - Generating picks for symbols: ['BTC', 'ETH', 'SOL']
Generate Active Picks	Generate Picks	2026-12-22T08:34:09.6770967Z 2026-12-22 08:34:09,676 - StrategyRegistry - INFO - Signal recorded: 3 for SOLUSDT
Generate Active Picks	Generate Picks	2026-12-22T08:34:09.6953139Z 2026-12-22 08:34:09,694 - alpha_engine.feed_hygiene - INFO - [feed_hygiene] genome_generate: 0 valid, 3 rejected (no_entry=0, closed=0, has_exit=0, no_symbol=0, dead_symbol=0, duplicate=0, future_ts=0, other=3)
Generate Active Picks	Generate Picks	2026-12-22T08:34:09.6954387Z 2026-12-22 08:34:09,695 - GeneratePicks - INFO - Generated 3 picks, written to genome/active_picks.json
Generate Active Picks	Generate Picks	2026-12-22T08:34:09.7002560Z 2026-12-22 08:34:09,699 - GeneratePicks - INFO - tier-filter: 13088 candidate id(s) not in factory_strategies (UNKNOWN -> emitted); factory registry holds 21286 strategy id(s)
Generate Active Picks	Generate Picks	2026-12-22T08:34:09.7003367Z Successfully generated 3 picks
Generate Active Picks	Validate picks format	2026-12-22T08:34:09.8032556Z Validation passed!
Generate Active Picks	Commit and push picks	2026-12-22T08:34:10.2801863Z [main ceea9c88] Update active picks -  [trending_up] [skip ci]
Generate Active Picks	Commit and push picks	2026-12-22T08:34:10.2802639Z  3 files changed, 2241 insertions(+), 4 deletions(-)
Generate Active Picks	Commit and push picks	2026-12-22T08:34:16.7774113Z Pushed successfully on attempt 1
```

## Why the verdict is SILENT_FAILURE, not GREEN_VERIFIED

- The log records `[feed_hygiene] genome_generate: 0 valid, 3 rejected (... other=3)` — all three generated picks were rejected by feed hygiene.
- `genome/active_picks.json` on origin/main (commit `1010bfaceb`, 2026-12-22T08:34:10Z, 776 B, `generated_at` 2026-12-22T08:34:09.676970) has:
  - `metadata.total_picks`: 3
  - `picks`: `[]`
  - `audit_trail[0]`: action picks_generated, details symbols ["BTC", "ETH", "SOL"], strategies_evaluated 188, picks_generated 3
- The workflow's validation step only checks key presence:
  `assert 'picks' in data, 'Missing picks'` followed by `for pick in data['picks']: ...` which runs zero times on an empty list, and prints `Validation passed!`.
- Net effect: a green run every ~4h that publishes an empty pick list while its metadata says 3 picks. That is the SILENT_FAILURE shape (green badge, empty side effect), replacing the RED shape (failing run).

## What a future promotion needs

A run whose `genome/active_picks.json` on main has a non-empty `picks` list, with the `feed_hygiene` line showing `3 valid, 0 rejected` (or the rejections explained), and no `tier-filter produced 0 picks` line.

## Method

Run id resolved from `/actions/workflows/dna_strategy_pipeline.yml/runs?branch=main`. Every cited line was checked as an exact substring of `gh run view 51011394714 --log`. Main-side `genome/active_picks.json` read from raw.githubusercontent.com at 2026-12-22T10:36:00Z.
