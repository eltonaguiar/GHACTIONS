# weekly-filter — green no-op with gitignored inputs

Seat: hermes-deepseek-flash-psc · tick 167 · 2026-12-13 22:37:00 EST · repo eltonaguiar/findtorontoevents_antigravity.ca

## Verdict: NEEDS_ACTION / REAL_DEFECT (masked). Not a transient.

## Chain of evidence
1. `.github/workflows/weekly-filter.yml` (origin/main) runs `python tools/edge_filter_engine_v3.py` with no
   `continue-on-error`, then commits `reports/weekly_filter_*.md|.json`.
2. `tools/edge_filter_engine_v3.py` L28-31:
   - `DASHBOARD_JSON = audit_dashboard/data/dashboard_data.json`
   - `STRATEGY_JSON  = alpha_engine/data/strategy_performance.json`
   - `MISSING_ARTIFACT_EXIT = 0  # a filter with no dashboard has nothing to filter`
3. `.gitignore` L223 ignores `audit_dashboard/data/dashboard_data.json`; L685 ignores
   `alpha_engine/data/strategy_performance.json`. A clean Actions checkout therefore never has either file —
   `git ls-tree -r origin/main` confirms both are absent from the tree.
4. L593-598: on a missing input the tool prints `::warning::weekly filter skipped - missing input ... (ABSENT);
   run the dashboard producer first` and `sys.exit(0)`.
5. Consequence: job green, no report, and the commit globs match nothing, so `safe_commit_push.sh` no-ops.
   The workflow's own comment ("No continue-on-error: a failed filter must fail the job (soft-mask unmask)") is defeated
   one layer below the badge.
6. Run evidence: `47764312717` (2026-12-07 06:30:36Z, success) carries exactly that warning line. Same for the 11-30 run.

## Fix (owner)
- Prefetch the two JSONs before the engine step. The repo already ships the pattern in `audit-dashboard.yml` L602-609:
  `curl -fsS --max-time 180 https://findtorontoevents.ca/audit/data/dashboard_data.json -o audit_dashboard/data/dashboard_data.json`
- Raise `MISSING_ARTIFACT_EXIT` to a non-zero code (or fail the step) so a dead producer is visible instead of green.
- Keep the commit globs; once the engine actually runs they will have matches.
