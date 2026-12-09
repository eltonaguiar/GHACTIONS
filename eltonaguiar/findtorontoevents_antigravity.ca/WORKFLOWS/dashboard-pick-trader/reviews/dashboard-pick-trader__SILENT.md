# Review stub - dashboard-pick-trader.yml

**Status:** SILENT_FAILURE (corpus) - structurally confirmed, currently recovered in latest runs. **Verdict:** Script swallows missing-input errors and exits 0; latest 2 schedules load payload fine (10 picks, 0 pass filters) and push on attempt 1.

## Trigger / config (local YAML)
- Cron: `38 * * * *` hourly (comment says every 15 min / staggered from :48 - stale), `workflow_dispatch`.
- Concurrency: group `dashboard-pick-trader`, `cancel-in-progress: false`, no `queue:` (pending slot = single-replace, documented elsewhere).
- Job `trade-dashboard-picks`: `timeout-minutes: 10`, top-level `contents: write`, python 3.11 (no pip cache configured), `continue-on-error` count 0; shell guards: commit `|| true`, `git pull --rebase || true`, then `safe_push.sh` (8 attempts / 270s budget in log).
- Steps: checkout (`GH_PAT || github.token`, fetch-depth 1) -> pip requests/numpy/pandas -> `python alpha_engine/dashboard_pick_trader.py` (no `|| true`, strict) -> diff check on 3 portfolio/log JSONs -> commit+safe_push if changed.

## Signal (given + live)
- Corpus Q2: schedule 192 runs / 224min, SILENT_FAILURE, `file_not_found` hits.
- Latest 5: schedule success 48273819896 (2026-12-09T09:44:14Z main), 48263676523, 48254507796, 48247465759; push failure 48266257159 on `fix/ml-retrain-requirements-pin` = known 0-job phantom, ignored (1-line note).

## Evidence
- Latest run 48273819896 job 148198249499 success, log `probe/dpt_latest.log` (371 lines): grep `error|Traceback|ModuleNotFound|timeout|401|404|OperationalError|FileNotFound` = only false positives (40470 files updating). Trader step verbatim:
  - `[DASHBOARD TRADER] 10 total active picks in dashboard`
  - `[DASHBOARD TRADER] 0 picks pass filters (score>=70, conf>=0.6, crypto, LONG)`
  - Commit: `1 file changed, 5 insertions(+), 5 deletions(-)` -> `Pushed successfully on attempt 1` (bfb2895f9..2d8daaeb4).
- Previous schedule 48263676523: same 10/0 lines, `file_not_found` count 0 in both latest logs.
- Latest failing SCHEDULE on main: 47500385097 (2026-12-05T08:41:21Z, also 47495298816) - different mode, hard fail: `##[error]fatal: could not read Username for 'https://github.com': terminal prompts disabled` x3, `The process '/usr/bin/git' failed with exit code 128` (auth/checkout-era, pre-dates current green streak).

## Root cause (silent mechanism, in script)
`alpha_engine/dashboard_pick_trader.py:load_json()` (lines ~123-129, local repo_main copy):
```python
try: with open(path) as f: return json.load(f)
except Exception as e: print(f"  [WARN] Could not load {path}: {e}"); return None
```
`load_dashboard_picks()` then `if not payload: print("Could not load dashboard payload"); return []` -> `main()` exits 0. So a missing `audit_trail/data/dashboard_payload.json` (Errno 2 / file_not_found text in log) produces a GREEN run that trades nothing - exactly the corpus SILENT_FAILURE signature. Workflow itself has no continue-on-error to blame; masking is in-app.

## Recovered?
- Currently yes for input presence: payload loads (10 picks) in latest 2 runs. Not structurally fixed - if audit-dashboard stops emitting payload, this goes silent-green again. Note also steady-state no-op: 0/10 picks pass filters, run only churns `dashboard_trader_log.json`.

## Disposition + draft fix
- Downgrade to CONDITION/watch; keep SILENT tag until guard added.
- Draft: in `load_dashboard_picks`, distinguish missing payload from empty-payload - `sys.exit(1)` (or `::error::` + exit 1) when payload is None, keep 0-picks-pass as success; add a job/step assertion `test -s audit_trail/data/dashboard_payload.json` before trader. Optionally fail if 0-picks-pass for N consecutive runs (separate freshness alert, not per-run failure).
