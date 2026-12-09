# Review stub — deploy-competition-to-site.yml (CONDITION)

- **Repo / path:** `.github/workflows/deploy-competition-to-site.yml` (214 lines, job `deploy`, ubuntu-latest)
- **Triggers:** push[main, competition/audit paths] + workflow_dispatch + workflow_run[8 upstreams incl. Algorithm Competition Refresh, Forward Test Daily, Cross-System Signal Aggregator, Audit Hourly Update; types:completed]
- **Given signature:** Q2, 1013 runs, 1454 min, `timeout:59` (~5.8%)
- Note: push failures on `fix/ml-retrain-requirements-pin` are the known 0-job conflict-marker phantom (0.0 min) — ignored throughout.

## Recent evidence (main)
| Run ID | Event | Conclusion | Wall | Created |
|---|---|---|---|---|
| 48275934161 | workflow_run | success | 1.2m | 2026-12-09T09:56Z |
| 48273173427 | workflow_run | success | 1.3m | 2026-12-09T09:40Z |
| 48272653341 | workflow_run | success | 1.4m | 2026-12-09T09:37Z |
| 48271555759 | workflow_run | success | 1.0m | 2026-12-09T09:31Z |
| 48267924633 | workflow_run | success | 0.8m | 2026-12-09T09:10Z |

Last 100 main runs: 93 success / 7 skipped / 0 failure / 0 cancelled.
Latest failure (main): **47516099342** (2026-12-05, workflow_run, job 145662325857 `deploy`, ~1.1m) — `cd: Login failed: 530 Login authentication failed` → `##[error]Process completed with exit code 1`. No main failure after 2026-12-05 (`status=failure` latest = this run); latest cancelled = 2026-12-01 (22s). Latest green log (48275934161): no timeout/error strings except config `set net:timeout 30` — no benign-vs-real timeout ambiguity in the green path.

## YAML facts
- **concurrency:** `ftp-deploy-audit-dashboard-${ref}`, `cancel-in-progress:false` (added 2026-11-16; comment: 3 trigger sources previously interleaved lftp puts → mixed-generation file sets).
- **timeout:** `timeout-minutes:30` (job execution normally 0.8–1.4m).
- **cache:** none (checkout only, no actions/cache, no pip cache).
- **continue-on-error:** 1 — mirror step to tdotevent.ca (line 175); primary findtorontoevents.ca step is NOT masked.
- **External/FTP:** lftp `set net:timeout 30`, `set net:max-retries 3`, `set cmd:fail-exit yes` (both sessions) — a fatal op aborts the session instead of burning retries on every subsequent put. No step-level retry loop; no curl verify. 2026-12-02 fix documented in-file: 55 failures/21d all `530 Login authentication failed` → prefer `secrets.FTP_HOST || secrets.FTP_SERVER` (the host the working audit-dashboard deploy uses).

## Classification: **RECOVERED**
Documented root causes (concurrency interleaving Nov 16; FTP host-secret mismatch Dec 2) have fixes in-file, `cmd:fail-exit yes` bounds FTP-hang burn, and the last ~4 days show zero main failures (latest Dec 5 auth blip) with sub-1.5m runs. Historical `timeout:59` predates / is inconsistent with current behaviour.
Watch (not hardening-blocking): mirror step `continue-on-error:true` can mask tdotevent.ca failures; primary step remains loud.

## Evidence notes
- Lean: runs lists (recent + branch=main 100 + status=failure/cancelled), jobs, failing-job and latest-green logs grepped to first error lines only; no full log dumped.
