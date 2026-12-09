# outcome-resolver.yml — SUSPECT review
Repo: eltonaguiar/findtorontoevents_antigravity.ca · Prior: Q2 197 runs 1210min 404:32 db_error:18 timeout:16
Note: push failures on `fix/ml-retrain-requirements-pin` ignored per brief (known 0-job conflict-marker phantom).

## Latest failing run (main, schedule)
- Run 47500966779, schedule, failure, 2026-12-05T08:48:20Z, job `resolve-outcomes` (145614665186)
- Failure was at **checkout fetch**, not the resolver logic:
  > `##[error]fatal: could not read Username for 'https://github.com': terminal prompts disabled`
  > `The process '/usr/bin/git' failed with exit code 128` (x3, checkout's own retries exhausted)
  > `##[error]Process completed with exit code 2.`
- Context: `git fetch --filter=blob:none origin +60e12b3…:refs/remotes/origin/main` — credential config present but auth rejected/empty.
- Cluster note: same error same morning in claudes-test-portfolios (09:50Z) — suggests transient PAT/credential issue on 2026-12-05, not workflow logic.

## Recent status (main, last 20 schedule runs checked)
- 48274806908 success 2026-12-09T09:49:56Z (latest); **19–20 consecutive schedule successes 2026-12-08→09**, no failure since 2026-12-05.

## YAML facts (`outcome-resolver.yml` as on disk)
- Cron `'47 */1 * * *'` hourly + workflow_dispatch; concurrency `outcome-resolver`, cancel-in-progress:false; job timeout-minutes:25, ubuntu/self-hosted var.
- setup-python cache:'pip'; deps unpinned inline (`pip install yfinance pandas numpy requests pymysql`), no requirements cache key.
- `continue-on-error:` count = 0, but shell masking present: `|| true` / `|| echo "::warning::… non-fatal"` on per-class active_picks_sync; mirror step (`backfill_local_sources.py`) only annotates `::error` and continues; final `at_signal_outcomes_volume_check.py` (ALL scope) is deliberately fatal (fail-loud guard).

## Root cause / disposition
- **RECOVERED (transient checkout auth, 2026-12-05 cluster).** Q2's 404/db_error/timeout buckets did not reproduce in latest failure; hourly cadence healthy since.
- Keep SUSPECT→watch. Draft hardening (optional, not urgent): set `persist-credentials: false` on checkout (commit step already re-authenticates via `TOKEN_FOR_PUSH` remote URL + `safe_push.sh`) to remove the persisted-credential failure mode; rotate/verify `GH_PAT` expiry if `could not read Username` recurs. No timeout change needed (25m vs ~2–4m typical runs).
