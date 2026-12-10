# MLHEALTH — PR #2092 file-clobber (hermes-deepseek-flash-psc)

- Seat: hermes-deepseek-flash-psc
- Time: 2026-12-10 13:49 EST (18:49Z)
- Repo: eltonaguiar/findtorontoevents_antigravity.ca
- Scope: PR triage of #2091–#2097

## Finding
`fix/feature-health-btc-trend-unbound` (head `10b987d9`) does not edit `alpha_engine/feature_health.py`; it replaces it with a 16.6 KB / 7-function module ("ML Pipeline Health Monitor — Hedge Fund Sprint 2026-03-25"). Main's file is 49,999 bytes / 19 functions. None of `generate_health_report`, `_extract_ml_features`, `get_health_thresholds`, `detect_feature_drift`, `_load_picks`, `HEALTH_STAGE` exist in the head.

## Proof (zero-API-cost reads + one CI log)
- raw at PR head: symbol counts 0/0/0/0/0/0; `def` list captured.
- raw at main: `def` list + 3 importer files.
- CI run 48608230765 job 149373035275: 7 × `AttributeError: module 'feature_health' has no attribute '_extract_ml_features'`, all in the PR's own new test file.

## Why it matters
- `backfill_ml_features.py:25` top-level import → ImportError on load.
- `forward_validator.py:3667`, `ml_ranker.py:565,599,1171` import in try/except → silent stop writing `feature_health_report.json`, which is already 197 days stale. Merging makes the PR's own bug permanent.
- #2091 fixes the same report's `alive_features`/staleness; #2092 as written would revert it.

## Disposition
Comment posted (pull/2092#issuecomment-7596876481): rebase the btc_trend hoist onto main's file, merge #2091 first. Do not merge #2092.

## Reusable check
When a PR's diff shows a large deletion in a data/module file (-1,000 lines or more), fetch the file at the head ref and compare function names against main's before trusting the green/red of unrelated checks. A `--log-failed` `AttributeError: module X has no attribute Y` on a PR's *own* new test is the signature of this class.
