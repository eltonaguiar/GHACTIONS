# walk-forward-backtest.yml — PROVISIONAL review stub (offline, YAML-only)

## Classification
**PROVISIONAL_CLEAN_YAML_ONLY**

## Corpus evidence (corpus, NOT live — no gh calls this pass)
- Corpus verdict: PROVISIONAL_GREEN (last run success, no log review yet); sweep CLEAN_IN_WINDOW.
- 1 run only (thin evidence, n=1); weekly Sun 08:15; last success 2026-12-06.
- CSV cross-check (`deep_dive_joined_2026-12-09.csv`): runs=1, failure_pct=0.0, minutes=7.0, avg_minutes=7.0, timeout=120, if_count=0, coe_count=0, cache_pip=False. Corpus note is the generic thin-corpus template — low weight at n=1.

## YAML facts (`.github/workflows/walk-forward-backtest.yml`)
- Cron: `'15 8 * * 0'` (Sun 08:15 UTC) + `workflow_dispatch` (inputs: strategies/symbols).
- timeout-minutes: 120 (≈17× the single observed 7.0-min run — ample, not undersized).
- Concurrency: group `${{ github.workflow }}-${{ github.ref }}`, cancel-in-progress: false (correct for a committer).
- Cache pip: N (`setup-python@v6`, python 3.11, no cache; uncached `pip install numpy pandas scipy yfinance scikit-learn`, plus a redundant second `pip install yfinance` in the forex step — cost wart only, absorbed by the 120-min timeout).
- continue-on-error count: 0. Workflow `if:` count: 0 (shell `if` in the commit step is not a workflow condition). `|| true` confined to optional `git add` files and the rebase pull.
- Permissions: `contents: write` only (plus `GH_PAT` env).
- Steps/scripts: py_compile of `walk_forward_backtester.py` / `generate_wf_audit_picks.py` / `forex_walk_forward_builtins.py` → `alpha_engine.walk_forward_backtester` → `alpha_engine.validation.institutional_backtest_suite` (`--bootstrap-sims 3000`) → `generate_wf_audit_picks` → `forex_walk_forward_builtins` → commit results JSONs via rebase + `.github/scripts/safe_push.sh` (guarded by results-file existence check).

## Assessment
No hardening trigger: writer-safe concurrency, generous timeout, no failure masking on any substantive step. Cache absence and the duplicate yfinance install are efficiency notes, not correctness risks.

## Draft fix
None required. Optional (non-blocking): add `cache: 'pip'` to setup-python and drop the duplicate forex-step `pip install yfinance`.

Live run/log re-verification pending (API quota reset 10:44Z) — recheck: runs?per_page=3 schedule/main + latest job log grep.
