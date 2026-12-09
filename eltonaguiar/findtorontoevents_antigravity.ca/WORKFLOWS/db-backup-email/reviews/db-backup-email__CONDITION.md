# db-backup-email - CONDITION (schedule) - VERIFIED OFFLINE

Repo: eltonaguiar/findtorontoevents_antigravity.ca

## YAML facts (verified)
Source: `C:\Users\zerou\AppData\Local\Temp\opencode\gha-review\.github\workflows\db-backup-email.yml` (237 lines)
- cron daily '32 4 * * *' (L10), workflow_dispatch (L11); steps: checkout/dep install (L31-34), deploy backup-runner PHP (L37), export+download dumps (L90), archive (L173), artifact upload 90d (L183-186), remove runner (L201), summary (L223).
- concurrency own group `${{ github.workflow }}-${{ github.ref }}` (L20), `cancel-in-progress: true` (L22).
- `timeout-minutes: 30` (L28), ubuntu-latest, no setup-python/cache, coe=0. Only `||true` is a head-preview (L107); `||echo` only cleanup attempt (L220) - no core-step masking.
- `timeout=300` urlopen (L133) is an in-script remote-call bound, not the job cap.
- Cross-check `deep_dive_joined_2026-12-09.csv`: runs=8, failure_pct=0.0, avg=2.4m, max_timeout=30, coe=0, cache_pip=False, GREEN_VERIFIED. Prior sweep tag: timeout:2/8.

## Run evidence
UNVERIFIED live: `gh api rate_limit` 2026-12-09T10:22Z remaining=0 (reset 10:44Z); no runs/logs fetched this pass. Offline proxies only (CSV above).

## Classification: CLEAN (CHANGED from provisional HARDEN)
Provisional HARDEN rested on timeout:2 tags, but 30m cap vs 2.4m avg = ~12.5x headroom with 0% failures contradicts job-level timeout pressure (same standard that keeps adaptive/equities CLEAN). cancel:true residual risk is minor: daily cron cannot overlap itself (24h gap >> 30m cap); only a manual redispatch can cancel an in-flight backup, and re-running is idempotent (same-date artifact overwritten). Note contrast db-sync-bidirectional, kept HARDEN for its 8/8 tag prevalence + mid-sync cancel.

## Draft fix
- None required now. Optional hygiene: `cancel-in-progress: true -> false`.
- Flip to HARDEN only if post-reset failing log (max 5 error lines) shows FTP/530 or genuine cap-long exports: then raise/split export step.
