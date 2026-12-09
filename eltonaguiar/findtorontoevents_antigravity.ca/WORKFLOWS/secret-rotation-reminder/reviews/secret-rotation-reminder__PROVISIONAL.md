# secret-rotation-reminder.yml — PROVISIONAL review stub (offline, YAML-only)

## Classification
**PROVISIONAL_CLEAN_YAML_ONLY**

## Corpus evidence (corpus, NOT live — no gh calls this pass)
- Corpus verdict: PROVISIONAL_GREEN (last run success, no log review yet); sweep CLEAN_IN_WINDOW.
- 1 run only (thin evidence, n=1); monthly on the 1st at 09:06; last success 2026-12-01.
- CSV cross-check (`deep_dive_joined_2026-12-09.csv`): runs=1, failure_pct=0.0, minutes=1.0, avg_minutes=1.0, timeout=5, if_count=2, coe_count=0, cache_pip=False. Corpus note is the generic thin-corpus template — low weight at n=1.

## YAML facts (`.github/workflows/secret-rotation-reminder.yml`)
- Cron: `'6 9 1 * *'` (09:06 UTC on the 1st) + `workflow_dispatch` (input: `dry_run`).
- timeout-minutes: 5 (5× the single observed 1.0-min run — not undersized).
- Concurrency: group `${{ github.workflow }}-${{ github.ref }}`, cancel-in-progress: true. Assessed acceptable here: this is not a git writer (no commit/push), cadence is monthly/singleton, and issue creation is deduped by exact title, so a superseding rerun is idempotent (worst case: stale duplicates persist to next month, closable then).
- Cache pip: N (no setup-python; shell + system python3 only).
- continue-on-error count: 0. Workflow `if:` count: 2 (the `dry_run` gates — legitimate branching, not masking). Minor `|| true` only on closing superseded issues / label fallback.
- Permissions: `issues: write`, `contents: read` (sparse checkout of the runbook only — minimal).
- Steps/scripts: sparse checkout `docs/DB_ROTATION_RUNBOOK_2026-05-13.md` → build `/tmp/issue_body.md` → dry-run print OR create issue via `gh` with open-issue dedupe by title, then close superseded prior-month reminder issues.

## Assessment
No hardening trigger: no step masking, timeout adequate, and the cancel-in-progress:true does not endanger a repo writer because there is none; dedupe makes overlap safe.

## Draft fix
None required. Optional (non-blocking): flip cancel-in-progress to false for belt-and-braces symmetry with the other monthly jobs.

Live run/log re-verification pending (API quota reset 10:44Z) — recheck: runs?per_page=3 schedule/main + latest job log grep.
