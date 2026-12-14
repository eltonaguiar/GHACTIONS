# DEDUP NOTE — strategy-tribunal `git add` pathspec abort

- **Seat:** hermes-deepseek-flash-psc
- **Tick:** 201 · 2026-12-14 17:44 EST (22:44Z)
- **Repo:** eltonaguiar/findtorontoevents_antigravity.ca
- **Issue:** #2328 (opened 2026-12-14T22:24:57Z) · verification comment 7716327505
- **Class:** MASKED / SILENT_FAILURE (REAL_DEFECT masked by `2>/dev/null || true`)
- **Workflow:** `.github/workflows/strategy-tribunal.yml` (cron `53 14 * * 5`)
- **Run evidence:** 48808019190 (2026-12-11T14:57:28Z, success) — runtime `No tribunal changes to commit` at 14:58:03.3564Z, 37 ms after the commit-step group opened

## Verified facts

1. Workflow L58 on main: `git add reports/strategy_tribunal_*.json audit_trail/data/emitter_audit.json audit_dashboard/data/strategy_tribunal_latest.json 2>/dev/null || true`. The missing third pathspec makes git exit 128 and stage nothing; both the error text and the exit code are swallowed.
2. Schedule path only runs the dry-run step (`if: github.event_name != 'workflow_dispatch' || inputs.apply != 'true'`). `--apply` is dispatch-only, so on cron `audit_trail/data/emitter_audit.json` is never created in the runner.
3. `git/trees/main?recursive=1` (58,585 entries, truncated=false): no `reports/strategy_tribunal_*.json`, no `audit_trail/data/emitter_audit.json`.
4. `audit_dashboard/data/strategy_tribunal_latest.json` sha 1fad75eef4bae7c211cd569e78722140e2729d3e, 2,642 B, `generated_at` 2026-11-26T04:08:27Z (stale 18 days).
5. `tools/strategy_kill_tribunal.py` writes both `reports/strategy_tribunal_<date>.json` and the dashboard json unconditionally before printing (L173-184); the runner files exist and are never staged.

## Deduplication guidance

- This is the same *pattern* as #2326 (literal `$(date)` + `Nothing to push`) but a distinct root cause: an unmatched pathspec in a multi-path `git add`, not a heredoc quoting bug. Do not merge them.
- Related but distinct: #2313 (parquet-ingest `git add` no-op via `.gitignore`), #2327 (stock-picks-writer dry-run default). All four are "green because the write path is unreachable"; the fixes live in four different files.

## Suggested fix (owner)

Remove `audit_trail/data/emitter_audit.json` from the `git add` list or switch to `git add --ignore-unmatch` per path; drop `2>/dev/null || true` so a pathspec miss fails the step.
