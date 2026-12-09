# db-sync-bidirectional - CONDITION (schedule) - VERIFIED OFFLINE

Repo: eltonaguiar/findtorontoevents_antigravity.ca

## YAML facts (verified; timeout rationale corrected)
Source: `C:\Users\zerou\AppData\Local\Temp\opencode\gha-review\.github\workflows\db-sync-bidirectional.yml` (526 lines)
- cron daily '41 8 * * *' (L16), workflow_dispatch (L17); legs: deploy sync scripts both hosts (L53,124), ensure tables (L176), Sync A->B (L212), Sync B->A (L333), prune (L452), cleanup (L479), summary (L513).
- concurrency own group (L35), `cancel-in-progress: true` (L37).
- `timeout-minutes: 30` (L43), ubuntu-latest, no cache, coe=0; `||echo` only on lftp cleanup attempts (L499,508) - failures otherwise surface.
- In-script remote bounds `urlopen timeout=60/120` at L199,241,284,323,361,404,442 - a leg routinely waiting out such a bound would log "timeout" every run while staying green.
- Cross-check `deep_dive_joined_2026-12-09.csv`: runs=8, failure_pct=0.0, avg=2.0m, max_timeout=30, coe=0, GREEN_VERIFIED. Prior sweep tag: timeout:8/8 (all sampled runs).

## Run evidence
UNVERIFIED live: `gh api rate_limit` 2026-12-09T10:22Z remaining=0 (reset 10:44Z); no runs/logs fetched this pass. Offline proxies only (CSV above). Post-reset: schedule/main per_page=2 (ignore push phantom `fix/ml-retrain-requirements-pin`), then only if latest schedule/main failed, job log grep <=5 lines to locate hanging leg.

## Classification: HARDEN (unchanged, rationale corrected)
NOT cap pressure: 30m vs 2.0m avg = 15x headroom makes a timeout raise pointless. Kept HARDEN because (1) timeout tag prevalence 8/8 is qualitatively unlike the 2-4/8-16 noise tags elsewhere - something timeout-shaped happens every run, possibly a leg silently waiting/falling back and syncing stale data green; (2) cancel:true can kill a two-direction sync mid-leg on manual redispatch, leaving A->B applied but B->A not.

## Draft fix
- `cancel-in-progress: true -> false` until sync idempotency proven.
- Add per-leg progress/heartbeat log lines (leg name + duration + rows) so the every-run timeout is attributable; only then raise cap or split directions if a leg is genuinely cap-long.
