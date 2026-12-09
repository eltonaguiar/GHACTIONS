# Review stub — live_tracker.yml (CONDITION)

- **Repo / path:** `.github/workflows/live_tracker.yml` (110 lines, job `update-dashboard`, `${vars.ACTIONS_RUNNER_LABEL || ubuntu-latest}`)
- **Triggers:** schedule `24 * * * *` (hourly :25) + push[main, dashboard paths] + workflow_dispatch
- **Given signature:** Q2, 199 runs, 354 min, `401:3`, `rate_limited:3` (~1.5% each — rare)
- Note: push failures on `fix/ml-retrain-requirements-pin` are the known 0-job conflict-marker phantom (0.0 min) — ignored.

## Recent evidence (main)
Recent green: 48271780269 schedule success 0.9m (2026-12-09T09:32Z), 48261926952 1.6m, 48252763558 0.9m, 48245893569 0.9m. Last 100 main runs: 97 success / 3 cancelled (all 2026-12-08 evening, see below).
Latest failure (main): **47499186612** (2026-12-05T08:27Z, schedule, job 145609103274, ~0.8m) and 47493990401 (same morning) — push step: `ERROR: Token validation failed (HTTP 401): Bad credentials` ×3 attempts → `##[error]Failed to push live dashboard after 3 attempts`, exit 1 fast. Same Dec 5 token blip seen in provenance-verify; no 401 failures since.
Latest non-green cluster: 48164839465 / 48165013763 / 48176104871 (2026-12-08 ~21:24–22:24Z, cancelled). Log for 48176104871 (job 147866417059, 22:31:27–23:01:29Z = full 30m): repeated GitHub-side `remote: error: packfile .../network.git/objects/pack/...pack index unavailable` from 22:35Z during push — server-side packfile incident, job killed at timeout. Runs before/after (incl. all Dec 9) succeed in ~1m.

## YAML facts
- **concurrency:** `${workflow}-${ref}`, `cancel-in-progress:false` (writer queueing rationale documented in-file).
- **timeout:** `timeout-minutes:30` vs ~1m typical execution.
- **cache:** none (setup-python 3.11 without cache; `pip install pandas numpy` per run).
- **continue-on-error:** 0.
- **External/push retry:** commit step loops 3 attempts (`git pull --rebase` + `bash .github/scripts/safe_push.sh`, `sleep 5` between), hard `exit 1` after 3 failures — failures are loud, not masked. Push token `TOKEN_FOR_PUSH: GH_PAT || github.token`; remote URL set with `GITHUB_TOKEN`. Pages deploy `peaceiris/actions-gh-pages` with `keep_files:true` (2026-12-08 fix documented: default wiped /audit + /riseoftheclaw hourly).

## Classification: **CLEAN**
Given signature is rare (401:3, rate_limited:3 in 199 runs) and both observed failure modes are external and already past: the Dec 5 401s were a transient bad-token morning (retries surfaced it correctly in <1m, then ~97/100 green), and the Dec 8 packfile cancellations were a GitHub server-side incident. YAML already has the relevant hardening — safe_push with retry loop, queue-not-cancel concurrency, generous timeout vs 1m runtime, fail-loud push step.
Watch only: 3×5s retry spacing is shallow against multi-minute GitHub-side hangs (Dec 8 burned 30m) — if packfile-index errors recur, lengthen backoff / rely on safe_push budget rather than the outer loop; not actionable from current evidence.

## Evidence notes
- Runs (recent, main-100, status=failure/cancelled), Dec 5 failure log and Dec 8 cancelled log grepped to first error lines. No full log dumped.
