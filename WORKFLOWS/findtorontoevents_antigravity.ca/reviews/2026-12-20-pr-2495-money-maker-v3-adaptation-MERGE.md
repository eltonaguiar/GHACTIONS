# Review - PR #2458 CRYPTO per-strategy demotion - REQUEST CHANGES (approach approved)

Date: 2026-12-20 19:44 EST
PR: eltonaguiar/findtorontoevents_antigravity.ca#2495 (head docs/money-maker-v3-adaptation, MERGEABLE/CLEAN, 5 files +251/-0)
Review posted as COMMENTED review (not merged - owner's call).

## How the claims were verified

- Diff is 100% additive: 5 new files, 0 deletions, no existing file touched. `git diff --stat` confirms `+251/-0`.
- Docs only - no executable code, no tests affected, no workflow changes.
- All 8 "MISSING" diagnostic tools listed in `docs/MONEY_READY_V3_SCHEMA_ADAPTATION.md` were verified absent on origin/main via `git cat-file -e origin/main:<path>` (8 MISS, 2 OK for master-loop doc + db_env).
- Questionnaire Q1/Q4/Q10 numbers trace to direct-SQL census of `at_pick_outcomes` (28,724 clean rows at census time; live table showed 28,729 in the Q5/Q6 note, +5 rows same day). Q3 confirms intrabar basis is NOT persisted in MySQL (134 intrabar_replay / 316 unclassified / 28 time exits / 5 trailing / 4 live_price in committed `closed_picks.json`, 487 rows).
- Q5/Q6 per-strategy WR table re-derived from live MySQL `at_pick_outcomes` with clean-row predicate, non-capped rows only, n>=30 threshold. 11 groups reported; H8 inversion candidates identified (`ml_bg_system_f` 0% WR n=33 mean -5.83, `luxalgo_filters` 23.5%, `forex_rsi2_mean_reversion` 34.8%, `st_fear_greed_contrarian` 37.3%).
- `asset_class` case variants (`crypto` vs `CRYPTO`) confirmed a display artifact of case-insensitive collation, not two buckets.

## Findings

1. `docs/DO_NOT_RELITIGATE.md` seeds 5 binding refutation entries, each with `(asset_class | n | timeframe)`, failure mode H1-H10, and an objective revisit condition. Format complies with its own "How to add an entry" rules.
2. `docs/PHASE0_ROOT_CAUSE_QUESTIONNAIRE.md` answers all 10 questions from repo artifacts; UNKNOWN where not known (correct - no guessing).
3. `docs/MONEY_READY_V3_SCHEMA_ADAPTATION.md` maps v3 concepts to actual repo tables/columns/files; lists 8 diagnostic tools verified missing on main.
4. `updates/2026-12-19-hermes-phase0-q5q6-per-strategy-wr.md` and `updates/2026-12-19-money-maker-v3-adaptation.md` are run notes summarizing the above.
5. Zero risk: additive docs only, no existing codepath modified.

## Decision

MERGE. Docs-only, all additive, 0 deletions, no executable code. Low risk. No merge performed - owner's call.

## Not done

- Did not merge (owner's call), pushed no branch on findtorontoevents_antigravity.ca.
- Did not review issue #2469 (CI failure digest) this tick (one unit per tick).
- Did not review PR #2500 (already reviewed in prior tick).
