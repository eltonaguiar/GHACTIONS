# Review stub — momentum-scanner.yml (CONDITION)

- **Repo / path:** `eltonaguiar/findtorontoevents_antigravity.ca` / `.github/workflows/momentum-scanner.yml`
- **Flagged:** CONDITION — schedule Q4 49 runs, 75 min, signature `timeout:4`
- **Reviewed:** 2026-12-09

## Run evidence (main, schedule only)
| Run # | Run ID | Created (UTC) | Event | Conclusion |
|---|---|---|---|---|
| 1202 | 48264046023 | 2026-12-09 08:46 | schedule | success |
| 1201 | 48231152805 | 2026-12-09 04:47 | schedule | success |
| 1200 | 48200043992 | 2026-12-09 00:53 | schedule | success |
| 1199 | 48157147141 | 2026-12-08 20:44 | schedule | success |
| 1198 | 48109624794 | 2026-12-08 16:44 | schedule | success |

- Last 100 schedule runs on `main`: **100 success / 0 failure / 0 timed_out**.
- Latest log (48264046023, ~70s run): warnings only — `Binance price fetch … failed: HTTP Error 451` (geo-restriction, non-fatal) and one `error: failed to push some refs` absorbed by `safe_push.sh` retry (job concluded success). No timeout/Traceback lines.
- Ignored phantom: run 1203 (48266040980) push/failure on `fix/ml-retrain-requirements-pin` = known 0-job phantom.

## YAML facts
- `on.schedule`: `41 */4 * * *` (every 4h) + `workflow_dispatch` (mode: full/gainers-only — note: input not wired into run steps)
- Concurrency: workflow/ref, `cancel-in-progress: false`
- Job `momentum-scan`: `timeout-minutes: 20`, runner `${{ vars.ACTIONS_RUNNER_LABEL || 'ubuntu-latest' }}`, Python 3.13
- `permissions: contents: write`
- No cache; `pip install pandas numpy requests` (unpinned); no `continue-on-error`, no explicit retries
- Commit: explicit `git add` of 6 output files `|| true`, `git pull --rebase origin main || true`, then `safe_push.sh` (bounded retry helper)

## Classification: **CLEAN**
Flagged `timeout:4` does not reproduce — 100/100 recent schedule runs on main succeed in ~1–2 min against a 20-min timeout. Latest-run anomalies (Binance 451, first push rejection) are benign/absorbed by `safe_push.sh` retries.

## Recommended hardening
- None required. Optional: add step `timeout-minutes` to Commit step (cf. kalshi-snapshot) so a hung rebase cannot burn the job — currently only the 20-min job cap bounds it.
