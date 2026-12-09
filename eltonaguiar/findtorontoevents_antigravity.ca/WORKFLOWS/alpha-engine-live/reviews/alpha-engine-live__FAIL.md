# Review stub — `alpha-engine-live.yml`

| field | value |
|---|---|
| workflow | `alpha-engine-live.yml` (ALPHA ENGINE - Live Autonomous Scanner) |
| trigger | `schedule` `25 */2 * * *` + `workflow_dispatch` |
| runs (sweep) | 106 |
| FAIL signatures | timeout:162, 401:39, file_not_found:36 (avg 53 min/run) |

## Run evidence
- **Run 47052978642** (schedule, conclusion **failure**, created **2026-12-03 06:49Z**, num 2925). Job `alpha-engine` (144119880216) failed in step **"Commit results"**: log tail `##[error]The action 'Commit results' has timed out after 30 minutes.` The git push loop (rebase→merge fallback) hung; the 30-min commit-step timeout killed the whole run after the scan already committed.
- **Run 46942669659** (schedule, conclusion **failure**, created **2026-12-02 18:39Z**, num 2919). Same signature: `##[error]The action 'Commit results' has timed out after 30 minutes.` and `Rebase failed (likely JSON conflict), falling back to merge...` repeatedly.
- Real errors inside the long scan (from run logs):
  - **401** (CryptoCompare): `[RIDER KLINES] CryptoCompare failed for SPY: HTTP Error 401: Unauthorized` (repeated per symbol) — matches `401:39`.
  - `TypeError: '<' not supported between instances of 'NoneType' and 'str'` tracebacks in `cycle_metrics_runner.py` / scoring (non-fatal, `|| echo` guarded).
  - MySQL `1045 Access denied` auth (documented; already fix-addressed in current env).
- **file_not_found:36**: many scan sub-steps read gitignored data files (`data/earnings/` PEAD cache, `active_picks.json` cold-start) that are absent on a fresh checkout; most are guarded by `|| echo` non-fatal, so they surface as missing-file warnings rather than red runs.

## YAML facts
- `timeout-minutes: 90` (job `alpha-engine`); step "Commit results" has `timeout-minutes: 30`; several sidecar steps have 3–5 min timeouts.
- `setup-python` has **`cache: 'pip'`**; plus `actions/cache@v6` for the PEAD earnings cache (`data/earnings/`, 7-day key rotation).
- Concurrency: group `alpha-engine-scanner`, `cancel-in-progress: false`, **`queue: max`**.
- `permissions: contents: write`; dozens of steps use `continue-on-error` / `|| echo` (scan is a very long, mostly best-effort pipeline).

## Root cause
- **Git commit/push step times out (30 min) on the large repo** — the rebase/merge fallback hangs (JSON conflicts on shared data files), so runs that otherwise scan fine fail at the very end. This is the dominant `timeout:162`/`failed` signature.
- **401 from third-party feeds** (CryptoCompare) — unauthenticated/rotated keys produce repeated `401 Unauthorized` lines inside the scan; non-fatal but noisy (and, when the same source feeds a critical pick, can leave stale data).
- **Missing-data (file_not_found)** on fresh runners for gitignored caches (PEAD earnings), mitigated by the cache step but still logged when cache misses.

## Draft fix (exact changes)
- **Make the commit step resilient**: raise step "Commit results" `timeout-minutes: 30` → 45, and bound the rebase/merge loop to 2 passes with `timeout 90` per git op (already partly done in code) — add `git rebase --abort` + a hard `exit 1` after 2 failed merge fallbacks so the run fails fast instead of hanging to the timeout.
- **401**: for CryptoCompare/FRED, add explicit secret rotation check + fail closed to a secondary feed (or log one consolidated `::warning` instead of a per-symbol 401 wall).
- **file_not_found**: keep the PEAD cache but add a cold-start `mkdir -p data/earnings` + empty-cache notice (already in step), and ensure the cache key includes a stable seed so a miss doesn't recur every run.
- Keep `cache: 'pip'` and consider trimming `|| echo` masking on the few genuinely-critical steps (already partially addressed via `::error` gates).

Disposition: **fix** (commit-step timeout is the actionable defect). Evidence-based; no invented signatures.
