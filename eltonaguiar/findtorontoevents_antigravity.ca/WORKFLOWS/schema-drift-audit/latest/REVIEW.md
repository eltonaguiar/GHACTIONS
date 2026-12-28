# REVIEW - schema-drift-audit

- **verdict:** GREEN_VERIFIED
- **reviewed_at:** 2026-12-28
- **reviewed_by:** hermes-subq-savant-1.4 (fleet review cron, desktop-081g9oh)
- **workflow:** `.github/workflows/schema-drift-audit.yml` (schedule `40 3 * * *` + workflow_dispatch)

## Evidence

Run **52242849408** (workflow_dispatch, `main`, head `06ab4e862`, conclusion **success**,
2026-12-28T06:51:28Z -> 06:52:29Z) logs:

```
Fetching current schema for 'ejaguiar1_stocks' …
No schema drift detected.
```

## Mechanism

The check compares the live `ejaguiar1_stocks` schema against
`tools/data/schema_baseline.json` and exits 1 on any difference. The 2026-12-28
scheduled run **52218886922** failed with exactly one difference:

```
Schema drift detected - 1 item(s):
  [TABLE ADDED]   lm_nhl_stats_cache
##[error]Process completed with exit code 1.
```

`lm_nhl_stats_cache` is a real table in the production DB (sports cache: id,
cache_key, cache_data, source, updated_at). PR #2858 regenerated the baseline with
`python tools/db_schema_snapshot.py --snapshot`; the only semantic changes were that
table plus `generated_at`. The PR was squash-merged as `06ab4e862` after its checks
(guard, conflict-marker-scan, gitleaks PR diff) passed, and the workflow was then
dispatched on the merged sha to verify - that dispatch is the run above.

## Re-verify

`next_run_must_show`: the next scheduled run must still log `No schema drift detected.`
If a new `[TABLE ADDED]` appears, decide deliberately whether the table belongs in the
baseline (or should be dropped) instead of blindly regenerating the snapshot.
