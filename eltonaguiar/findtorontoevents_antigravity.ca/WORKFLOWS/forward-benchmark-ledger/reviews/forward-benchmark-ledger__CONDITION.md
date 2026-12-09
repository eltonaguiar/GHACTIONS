# Review stub — forward-benchmark-ledger.yml (CONDITION)

- **Repo / path:** `eltonaguiar/findtorontoevents_antigravity.ca` / `.github/workflows/forward-benchmark-ledger.yml`
- **Flagged:** CONDITION — schedule Q4 18 runs, 56 min, signature `timeout:4 rate_limited:1`
- **Reviewed:** 2026-12-09

## Run evidence (main, schedule only)
| Run # | Run ID | Created (UTC) | Event | Conclusion |
|---|---|---|---|---|
| 33 | 48265030874 | 2026-12-09 08:52 | schedule | success |
| 32 | 48023782310 | 2026-12-08 08:52 | schedule | success |
| 31 | 47784468104 | 2026-12-07 08:52 | schedule | success |
| 28 | 47630143091 | 2026-12-06 08:52 | schedule | **failure** |

- All schedule runs on `main`: **22 success / 2 failure** (24 total; workflow is new, run #33 overall).
- Latest failing schedule run 47630143091, job `refresh` (146037289032) failure. Log (first error lines):
  ```
  File "tools/build_forward_clock.py", line 95, in <module> main()
  File "tools/build_forward_clock.py", line 69, in main    plan = ft.load_plan()
  AttributeError: module 'forward_tracker' has no attribute 'load_plan'
  ##[error]Process completed with exit code 1.
  ```
  Fail-loud by design (step comment: if benchmark/clock breaks, excess column silently rots). Run lasted ~3 min vs 20-min timeout — **not** a timeout; `rate_limited` hits in that log are the branch name `fix/deploy-rise-artifact-rate-limit` in fetch output, not HTTP 429.
- Fix verified in tree: `tools/build_forward_clock.py:31` now `import forward_tracker_of_edges as ft`, and `tools/forward_tracker_of_edges.py:121 def load_plan():` exists; file header documents the wrong-module import (`tools/forward_tracker.py` has neither `load_plan` nor `decide`). Runs 31–33 schedule since then all success.
- Ignored phantom: run 34 (48266388788) push/failure on `fix/ml-retrain-requirements-pin` = known 0-job phantom.

## YAML facts
- `on.schedule`: `51 8 * * *` (daily 08:51 UTC) + `workflow_dispatch`; no push trigger (cancel-cascade guard)
- Concurrency: group `forward-benchmark-ledger`, `cancel-in-progress: false`
- Job `refresh`: `timeout-minutes: 20`, `ubuntu-latest`, `fetch-depth: 0, filter: blob:none`
- `permissions: contents: write`
- No cache; `pip install requests pandas yfinance -q` (unpinned); no `continue-on-error`
- Dashboard fetch: `curl -fsS --max-time 180 … || echo "::warning::…"` (benign-pattern guard: CDN miss skips excess scoring, keeps prior JSON); `pick_excess` gated on non-empty snapshot
- Commit: narrow explicit `git add` (3 JSONs + optional ledger), `assert_no_conflict_markers.sh`, `[skip ci]`, `safe_push.sh` bounded retry

## Classification: **RECOVERED**
Latest schedule failure was a real code bug (`AttributeError: forward_tracker.load_plan` in fail-loud Build-forward-clock step), not the flagged timeout/rate-limit signature. The import fix is in tree and the 3 schedule runs since (Dec 7–9) are green.

## Recommended hardening
- None required for GHA. Keep fail-loud on benchmark/clock steps; the `curl --max-time 180 || warning` benign-skip pattern for the dashboard snapshot is correct as-is.
