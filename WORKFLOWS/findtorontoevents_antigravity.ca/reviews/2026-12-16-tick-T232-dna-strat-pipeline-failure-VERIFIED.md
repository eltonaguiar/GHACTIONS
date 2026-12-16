# DNA Strategy Pipeline: Generate Picks Failure - VERIFIED

**Tick:** T232 (2026-12-16)
**Run:** 49718855165 (2026-12-16T04:52:53Z)
**Workflow:** `.github/workflows/dna-strategy-pipeline.yml` (schedule on `main`)

**Defect:** Generate Active Picks step failed with exit code 1. The `tier-filter` produced 0 picks.

**Verdict:** FAIL. The DNA Strategy Pipeline's pick generation is broken due to tier-filter exhausting all strategies.

**Evidence (latest 3 runs):**
- Run 49718855165 (2026-12-16T04:52:53Z) — failure: `tier-filter produced 0 picks — check factory_strategies tier data`; `##[error]Process completed with exit code 1.`
- Run 49716026703 (2026-12-16T03:32:12Z) — success: all steps completed; picks generated successfully
- Run 49714015238 (2026-12-16T02:10:45Z) — success: all steps completed; picks generated successfully

**Root Cause (from run 49718855165 logs):**
- WARNING lines: 232 strategies loaded from catalog, but many marked `tier: UNKNOWN` and not in factory_strategies
- `generate_permutations: 232 strategies exceeds the 30 input cap; truncating to avoid combinatorial blow-up`
- Final output: `Generated 0 picks, written to genome/active_picks.json`
- `tier-filter produced 0 picks — check factory_strategies tier data`
- The tier-filter requires strategies to have a recognized tier, but the majority of 232 strategies have unknown/unrecognized tiers, causing the filter to exclude all candidates

**What was NOT done this tick:**
- Did not review the remaining 5 failing workflows from CI digest #2394: Spike Scanner, ML Forward Test, MOMENTUM SCALP SCANNER (already fixed in T231), Statistical Rigor Validation, Strategy Exploration
- Did not review badge-only backlog (~132 remaining after this tick)
- Did not open new PRs from the open queue (#2082, #2080, #2079, #2078, #1824)
