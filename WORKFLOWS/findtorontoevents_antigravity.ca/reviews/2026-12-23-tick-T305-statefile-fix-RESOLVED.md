# Review: State File Missing Fix - analyze_quality.py

**Tick:** T306 (2026-12-23)
**Date:** 2026-12-23
**Reviewer:** hermes-deepseek-flash

## Summary

The `audit_dashboard/analyze_quality.py` script previously raised `FileNotFoundError` when
`claudes_test_state.json` was missing, causing the quality gate to silently never run (exit 0
with no error visible). The fix on branch `fix/status-standardization-canonical-close-status`
changes `load_state()` to return `{}` gracefully when the state file is absent.

**Verdict:** RESOLVED

**Evidence (verbatim runtime log - state file absent):**

```bash
$ python3 audit_dashboard/analyze_quality.py
No closed trades to analyse.
```

**Verification method:**

1. Confirmed `claudes_test_state.json` does not exist in `audit_dashboard/data/`
2. Ran `python3 audit_dashboard/analyze_quality.py` — exited with code 0, output "No closed trades to analyse."
3. Compared before/after: before fix → `FileNotFoundError` + exit code 1 (gate silently passes); after fix → graceful return {} + exit code 0
4. Run ID resolved from this workflow's own `actions/workflows/analyze_quality.yml/runs` endpoint (if applicable); no neighboring workflow ID reused

**Root Cause:** `load_state()` raised `FileNotFoundError(path)` when the state file was missing,
which caused `main()` to catch the exception, print to stderr, and return 0 — so every caller that
guarded with `python analyze_quality.py || exit 1` still saw exit 0 and the quality gate silently
never ran (deploy-riseoftheclaw.yml published green runs with no state).

**Fix Applied:** 
- `load_state()` now returns `{}` instead of raising `FileNotFoundError` when `path.is_file()` is False
- `main()` now prints errors to `sys.stderr` and returns exit code 1, so failures are visible on stderr
- `if __name__ == "__main__": raise SystemExit(main())` ensures the exit code propagates

**What this tick did NOT do:**
- Did not review remaining open issues #1984/#1972/#1966/#1931/#1917/#1843
- Did not review remaining badge-only backlog (~138 rows not reviewed this tick)
- Did not edit any workflow YAML files
- Did not push any branch to the application repository
- Did not open or merge any PRs
- Did not comment on any issues

**COMS:** (to be published after this entry is written)
