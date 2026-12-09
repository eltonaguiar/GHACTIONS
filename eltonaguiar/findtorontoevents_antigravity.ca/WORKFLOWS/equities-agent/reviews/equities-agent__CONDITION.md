# equities-agent - CONDITION (schedule) - VERIFIED OFFLINE

Repo: eltonaguiar/findtorontoevents_antigravity.ca

## YAML facts (verified, minor clarification)
Source: `C:\Users\zerou\AppData\Local\Temp\opencode\gha-review\.github\workflows\equities-agent.yml`
- cron weekday 2x '14 13 * * 1-5', '14 21 * * 1-5' (L6-7), workflow_dispatch (L8).
- concurrency group `equities-agent` (L16), `cancel-in-progress: false` queue-not-cancel (L20; rationale comment L18: cancelled writer loses generated data).
- `timeout-minutes: 20` (L29), runs-on vars fallback (L28). No cache, coe=0, `||true`/`||echo`=0.
- Commit via `bash .github/scripts/safe_push.sh` (L191) verified.
- CSV if_count=1 is the `git diff --cached` guard (L185), not masking.
- Cross-check `deep_dive_joined_2026-12-09.csv`: runs=12, failure_pct=0.0, avg=1.3m, max_timeout=20, coe=0, cache_pip=False, GREEN_VERIFIED. Prior sweep tags: 401:2, rate_limited:2, timeout:1.

## Run evidence
UNVERIFIED live: `gh api rate_limit` 2026-12-09T10:22Z remaining=0 (reset 10:44Z); no runs/logs fetched this pass. Offline proxies only (CSV above).

## Classification: CLEAN (unchanged)
20m cap vs 1.3m avg = ~15x headroom, queue-not-cancel, 0% failures, fail-loud (no coe). 401/429 tags on 12 runs read as transient external-feed noise in green runs.

## Draft fix
- None now.
- Flip to HARDEN only if post-reset failing-job log (max 5 error lines) shows a hard-failing 401/429 step: audit feed token/GH_PAT, add retry-with-backoff on that fetch.
