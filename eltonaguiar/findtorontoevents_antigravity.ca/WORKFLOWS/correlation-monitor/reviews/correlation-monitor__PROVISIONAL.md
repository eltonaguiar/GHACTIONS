# correlation-monitor.yml — PROVISIONAL review stub (offline, YAML-only)

## Classification
**PROVISIONAL_CLEAN_YAML_ONLY**

## Corpus evidence (corpus, NOT live — no gh calls this pass)
- Corpus verdict: PROVISIONAL_GREEN (last run success, no log review yet); sweep CLEAN_IN_WINDOW.
- 32 runs, 0% fail; every 6h at :42; 2 logs held; last success 2026-12-08.
- CSV cross-check (`deep_dive_joined_2026-12-09.csv`): runs=32, failure_pct=0.0, minutes=75.0, avg_minutes=2.3, timeout=10, if_count=0, coe_count=0, cache_pip=True. Corpus note: "green but score constant 0.0/100 HIGH_RISK every run; degenerate metric" — amounting to a log-content caveat, not a YAML defect (no coe/masking below; failures would surface).

## YAML facts (`.github/workflows/correlation-monitor.yml`)
- Cron: `'42 0,6,12,18 * * *'` + `workflow_dispatch`.
- timeout-minutes: 10 (≈4× corpus avg 2.3 min — not undersized).
- Concurrency: group `correlation-monitor`, cancel-in-progress: false (correct for a committer).
- Cache pip: Y (`setup-python@v6`, python 3.11, `cache: 'pip'`); then `pip install requests yfinance`.
- continue-on-error count: 0. Workflow `if:` count: 0.
- Permissions: `contents: write` only.
- Steps/scripts: checkout (`GH_PAT || github.token`) → `python alpha_engine/correlation_monitor.py` → commit `alpha_engine/data/correlation_report.json` (rebase + `.github/scripts/safe_push.sh`; no-op if unchanged).

## Assessment
No YAML hardening trigger: timeout adequate, no cancel-in-progress on this writer, no failure masking. The corpus "constant 0.0/HIGH_RISK" note must be confirmed/refuted from the actual job log at re-verification; if real, it's a metric/payload issue in `correlation_monitor.py`, out of YAML scope.

## Draft fix
None required (YAML). Optional, pending log recheck only: if score is degenerate-constant, fix the monitor script/output, not this workflow.

Live run/log re-verification pending (API quota reset 10:44Z) — recheck: runs?per_page=3 schedule/main + latest job log grep.
