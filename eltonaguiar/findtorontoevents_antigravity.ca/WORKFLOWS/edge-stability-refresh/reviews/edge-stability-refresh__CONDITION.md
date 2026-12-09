# edge-stability-refresh - CONDITION (schedule) - VERIFIED OFFLINE

Repo: eltonaguiar/findtorontoevents_antigravity.ca

## YAML facts (verified, minor addition)
Source: `C:\Users\zerou\AppData\Local\Temp\opencode\gha-review\.github\workflows\edge-stability-refresh.yml`
- cron daily '29 0 * * *' (L6), workflow_dispatch (L7).
- concurrency shared group `edge-stability-shared` (L14; comment L10-12 explains serialization with twin workflow), `cancel-in-progress: false` (L16).
- `timeout-minutes: 15` (L30), ubuntu-latest (L29). coe=0.
- Already hardened: pip cache `cache: 'pip'` + dependency path (L40-41), `curl --retry 3` on dashboard fetch (L45), safe_push fail-loud commit.
- Minor: one `pip install pymysql ... || true` (L76) in FTP step (L70-76) - if that install fails the following FTP python fails loud, so not core masking.
- Cross-check `deep_dive_joined_2026-12-09.csv`: runs=9, failure_pct=0.0, avg=2.7m, max_timeout=15, coe=0, cache_pip=True (only batch member with pip cache), GREEN_VERIFIED. Prior sweep tags: timeout:4, rate_limited:1.

## Run evidence
UNVERIFIED live: `gh api rate_limit` 2026-12-09T10:22Z remaining=0 (reset 10:44Z); no runs/logs fetched this pass. Offline proxies only (CSV above).

## Classification: CLEAN (unchanged)
15m vs 2.7m avg (~5.6x), cache+curl retries+safe_push+queue-not-cancel, 0% failures. timeout:4/9 not corroborated as job-level timeouts (FTP `timeout=30` socket arg L83 is a plausible log-string source).

## Draft fix
- None now.
- Flip only if post-reset logs show job-level timeouts: 15 -> 25 and extend fetch retries; do not touch working safe_push path.
