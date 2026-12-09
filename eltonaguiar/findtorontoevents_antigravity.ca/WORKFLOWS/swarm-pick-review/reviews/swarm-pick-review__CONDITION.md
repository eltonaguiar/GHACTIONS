# swarm-pick-review - CONDITION (schedule) - VERIFIED OFFLINE

Repo: eltonaguiar/findtorontoevents_antigravity.ca

## YAML facts (verified)
Source: `C:\Users\zerou\AppData\Local\Temp\opencode\gha-review\.github\workflows\swarm-pick-review.yml` (91 lines)
- cron daily '48 3 * * *' (L7), workflow_dispatch (L8); concurrency `swarm-pick-review`, `cancel-in-progress: false` (L15-17).
- `timeout-minutes: 15` (L22), ubuntu-latest, setup-python no cache, coe=1.
- Steps: install (L34) -> Promote tournament consensus picks `continue-on-error: true` (L44-45) -> Resolve (L53) -> Weekly review (L56) -> All-time review (L59) -> Pattern miner (L62) -> Validate store (L65) -> AI leaderboard (L68) -> Commit if changed (L74). No `||true`/`||echo`.
- Comment L39-43 verified: promotion step was previously missing entirely, store stuck at 38 picks since 2026-05-12 (EAGLE P1-02, 2026-05-27) - documented precedent of this exact step freezing silently.
- Cross-check `deep_dive_joined_2026-12-09.csv`: runs=8, failure_pct=0.0, avg=2.6m, max_timeout=15, coe=1, GREEN_VERIFIED. Prior sweep tags: timeout:3, rate_limited:1.

## Run evidence
UNVERIFIED live: `gh api rate_limit` 2026-12-09T10:22Z remaining=0 (reset 10:44Z); no runs/logs fetched this pass. Offline proxies only (CSV above).

## Classification: HARDEN (unchanged; rationale is coe-on-promotion, not timeout)
15m vs 2.6m avg (~5.8x) is adequate. Risk: coe on the promotion step means a promotion failure stays green while resolve/review/commit proceed - precisely the historical freeze mode (38 picks, 2026-05-12->05-27), now with a comment proving it happened before. Validate-store (L65) checks schema, not pick-count delta.

## Draft fix
- After promote step, add verdict: warn/fail if step failed or swarm_picks count unchanged for N consecutive runs; surface promoted-count in summary.
- Optional: pip cache. Raise timeout only if post-reset log (<=5 error lines) confirms job-level timeouts.
