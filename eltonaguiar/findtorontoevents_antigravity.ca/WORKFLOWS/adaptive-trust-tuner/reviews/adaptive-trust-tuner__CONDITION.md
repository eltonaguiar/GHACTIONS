# adaptive-trust-tuner - CONDITION (schedule) - VERIFIED OFFLINE

Repo: eltonaguiar/findtorontoevents_antigravity.ca

## YAML facts (verified, no correction)
Source: `C:\Users\zerou\AppData\Local\Temp\opencode\gha-review\.github\workflows\adaptive-trust-tuner.yml`
- cron 2x daily '16 0,12 * * *' (L6), workflow_dispatch (L7).
- concurrency own group (L12), `cancel-in-progress: false` (L14).
- `timeout-minutes: 10` (L26). No cache, coe=0, retry=0 (anchored grep, matches CSV).
- Cross-check `deep_dive_joined_2026-12-09.csv`: runs=16, failure_pct=0.0, avg=1.1m, max_timeout=10, if=0, coe=0, cache_pip=False, GREEN_VERIFIED. Prior sweep tags: timeout:4, rate_limited:1.

## Run evidence
UNVERIFIED live: `gh api rate_limit` 2026-12-09T10:22Z remaining=0 (reset 10:44Z); no runs/logs fetched this pass. Offline proxies only (CSV above).

## Classification: CLEAN (unchanged)
10m cap vs 1.1m avg = ~9x headroom, queue-not-cancel, 0% failures in CSV sample. timeout:/rate_limited: sweep tags are most consistent with transient log strings in green runs, not job-level 10m timeouts (a job-level timeout would not average 1.1m).

## Draft fix
- None now.
- Flip to HARDEN only if post-reset logs (max 5 error lines) show job-level timeouts on the external fetch: raise 10 -> 20 and add retry/backoff there. Optional pip cache.
