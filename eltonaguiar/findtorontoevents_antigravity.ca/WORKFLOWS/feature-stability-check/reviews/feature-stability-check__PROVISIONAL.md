# feature-stability-check.yml — PROVISIONAL review stub (offline, YAML-only)

## Classification
**PROVISIONAL_CLEAN_YAML_ONLY**

## Corpus evidence (corpus, NOT live — no gh calls this pass)
- Corpus verdict: PROVISIONAL_GREEN (last run success, no log review yet); sweep CLEAN_IN_WINDOW.
- 1 run only (thin evidence, n=1); weekly Mon 06:23; last success 2026-12-07.
- CSV cross-check (`deep_dive_joined_2026-12-09.csv`): runs=1, failure_pct=0.0, minutes=1.0, avg_minutes=1.0, timeout=10, if_count=0, coe_count=0, cache_pip=False. Corpus note is the generic thin-corpus template ("recent window contains failures; pending log re-check") — treat with caution at n=1.

## YAML facts (`.github/workflows/feature-stability-check.yml`)
- Cron: `'23 6 * * 1'` (Mon 06:23 UTC) + `workflow_dispatch`.
- timeout-minutes: 10 (10× the single observed 1.0-min run — not undersized on current evidence).
- Concurrency: group `${{ github.workflow }}-${{ github.ref }}`, cancel-in-progress: false (correct for a committer).
- Cache pip: N (`setup-python@v6`, python 3.11, no cache; no pip install step — relies on preinstalled env for the imported module).
- continue-on-error count: 0. Workflow `if:` count: 0.
- Permissions: `contents: write` only.
- Steps/scripts: `python -m py_compile alpha_engine/feature_stability_monitor.py` → inline `run_full_analysis()` import → commit six JSON reports (`feature_stability_report`, `feature_correlation`, `feature_discovery`, `feature_dead_cleanup`, `feature_importance_history`, `feature_dead_history`) via rebase + `.github/scripts/safe_push.sh`.

## Assessment
No hardening trigger: no coe/masking constructs, writer-safe concurrency, timeout ample vs observed runtime. Visibility caveat (not masking): the analysis step only *prints* `WARNING:` when unstable>5 or removals>10 and never exits non-zero, so findings appear in logs but never turn the job red — acceptable for a report-only weekly, worth confirming intent at log recheck.

## Draft fix
None required. Optional (non-blocking): `sys.exit(2)` after printing WARNING if a red run on critical findings is desired.

Live run/log re-verification pending (API quota reset 10:44Z) — recheck: runs?per_page=3 schedule/main + latest job log grep.
