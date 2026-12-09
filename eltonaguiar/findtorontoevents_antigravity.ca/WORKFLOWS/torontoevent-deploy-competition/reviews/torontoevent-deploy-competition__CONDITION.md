# Review stub — torontoevent-deploy-competition.yml (CONDITION)

- **Repo / path:** `.github/workflows/torontoevent-deploy-competition.yml` (134 lines, job `deploy`, ubuntu-latest)
- **Triggers:** push[main, competition paths] + workflow_dispatch + workflow_run[Algorithm Competition Refresh, Forward Test Daily, Audit Hourly Update, Fast Trading Variants Master Scheduler; completed]
- **Given signature:** Q2, 191 runs, 408 min, `timeout:16` (~8.4%)
- Note: push failures on `fix/ml-retrain-requirements-pin` are the known 0-job conflict-marker phantom (0.0 min) — ignored.

## Recent evidence (main)
Recent green: 48271555901 workflow_run success 1.5m (2026-12-09T09:31Z), 48261809506 1.4m, 48252676560 1.0m, 48245833286 1.1m. Last 100 main runs: 96 success / 3 cancelled / 1 skipped. **`status=failure&branch=main` returns none** — all non-green is the cancelled cluster:
- 47618493178 (2026-12-06T06:33Z, cancelled, 30.3m), 47660684422 (2026-12-06T14:24Z, 30.3m), 47691185615 (2026-12-06T19:23Z, 30.3m) — three consecutive ~30m burns on Dec 6.

Latest non-green log (47691185615, job 146213791159, 19:23:51–19:54:05Z = full 30m timeout, orphan lftp terminated), first error lines:
```
mkdir: Fatal error: max-retries exceeded
cd: Fatal error: max-retries exceeded (Connection timed out)
put: STOCKS/competition/index.html: Fatal error: max-retries exceeded
put: STOCKS/competition/competition-slim.json: Fatal error: max-retries exceeded
... (each op ~90s: net:timeout 30 x retries, repeated for every file)
Terminate orphan process: pid (...) (lftp)
```
Latest green log (48271555901): clean, no timeout/error hits except `set net:timeout 30` config.

## YAML facts
- **concurrency:** `${workflow}-${ref}`, `cancel-in-progress:false` (good; prevents interleaved puts).
- **timeout:** `timeout-minutes:30`; normal execution 0.9–1.5m, so 30m is consumed only by FTP-hang retry burn.
- **cache:** none. **continue-on-error:** 0 — but failure is soft-masked another way (below).
- **External/FTP retry:** lftp `set net:timeout 30`, `set net:max-retries 3` — **no `set cmd:fail-exit yes`** (cf. sibling deploy-competition-to-site.yml which has it on both sessions), **no session-level timeout**, no step retry, no preflight. Post-lftp branch only `echo "::warning::FTP upload ... failed"` with implicit exit 0 if lftp returns non-zero without fail-exit. Host guard present (`assert_ftp_host.sh reject 50webs/ejaguiar`, 2026-04-17).

## Classification: **HARDEN**
The Dec 6 mechanism is still live in YAML: when the GoDaddy FTP host stops responding, lftp retries every mkdir/cd/put (~20 ops × ~90s) instead of aborting on first fatal, burning the full 30m job timeout (3× on Dec 6, signature `timeout:16`). Recent green runs show the happy path is recovered, but nothing in the file would stop a recurrence from burning 30m/run again — and a completed-but-failed upload can report success (warning-only else branch).

## Hardening draft
```yaml
lftp -u "$FTP_USER,$FTP_PASS" "$FTP_SERVER" << FTPEOF
set ssl:verify-certificate no
set net:timeout 15
set net:max-retries 2
set cmd:fail-exit yes          # <-- add: abort session on first fatal op (sibling parity)
...
FTPEOF
if [ $? -eq 0 ]; then echo "=== Deployed ==="; else echo "::error::FTP upload failed"; exit 1; fi  # <-- fail loud
```
Plus: wrap the lftp call in a session cap (e.g. `timeout 600 lftp ...`) so a hung host cannot consume the 30m job budget op-by-op; optionally a short preflight login probe (`curl --max-time 15` FTP login, warning-only) to distinguish host outage from credential failure in the log. Do not add `continue-on-error` — the fix is fail-fast + fail-loud.

## Evidence notes
- Runs (recent, main-100, status=failure/cancelled), Dec 6 cancelled job log + latest green log grepped to first error lines. No full log dumped.
