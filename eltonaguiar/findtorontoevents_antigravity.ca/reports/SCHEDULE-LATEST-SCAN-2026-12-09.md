# Latest scheduled-run scan — all 336 scheduled workflows (2026-12-09 10:45Z)

## Method (no hand-waving)

- Enumerated every `.github/workflows/*.yml` **on origin/main** that declares `schedule:` → **336** files (read via `git show`, not the local worktree, which is 378k commits off).
- REST `GET /repos/{repo}/actions/workflows/{file}/runs?per_page=1&event=schedule` for each → latest schedule run per workflow (336 calls).
- Downloaded and parsed the **logs zip of every one of the 316 successful latest runs** and grepped emitted annotations only (`##[error]`, `::error`, `[ERROR]`, `Traceback`) — script text echoed by the runner was filtered out, so these are errors the job actually printed.
- Read the **full log zip of all 5 failed runs**.
- Raw evidence committed next to this file: `schedule-latest-runs-2026-12-09.json`, `schedule-latest-log-scan-2026-12-09.json`.

## Result

| bucket | count |
|---|---|
| latest schedule run = success | 316 |
| …of those, truly clean (no emitted error, no traceback) | **299** |
| …of those, GREEN but logged a real error (masked) | **17** |
| latest run = failure | 5 |
| latest run still in progress/pending at capture | 12 |
| no schedule run at all | 3 (`_schedule-fields.yml` reusable helper, `backup-verify.yml` monthly-on-15th, `full-site-js-errors.yml` weekly-Monday) |

## The 5 red runs — mechanism and fix

1. **gha-skipped-run-gate run 27 — self-inflicted, retracting my earlier suspicion of a gate defect.** Log: `[skipped-gate] cannot enumerate runs: HTTP Error 403: Forbidden` → exit 2 ("could not evaluate"). The gate walks ~410 workflows through REST every 2 h; the shared PAT hit 0/5000 core at 10:18Z (spent by audit tooling, including this session) and the gate ran at 10:29Z. Offending runs are still enumerated as candidates. This is exactly the same 403 seen in the GHACTIONS commit `6d0cc67c` (second quota exhaustion at 10:18Z). Fix: on 403/429, exit 0 with a `::warning` and re-arm at the next slot instead of failing the workflow, or give the gate its own token.
2. **portfolio-trackers run 4340** — `error: failed to push some refs` → `Push failed on attempt 1/2` → `::error::Commit/push budget 360s exhausted before backoff; aborting`. Pure push-cadence loss against a main branch taking a bot commit every 15–20 s; the two Python trackers above it printed their `::warning` fallbacks but the payload stayed on the runner. Fix: raise `MAX_TOTAL_SECONDS` for this writer and add `push_with_cadence_backoff.sh`, or move this workflow's outputs to a dedicated data branch/paths so it stops racing.
3. **dna-mutation-cycle run 204** — `alpha_engine/dna_mutation_engine.py:386` → `identify_mutation_candidates(...)` → `TypeError: '>' not supported between instances of 'NoneType' and 'int'`. Real code bug on a None score/age. Fix: guard the comparison (e.g. `if x is None: continue`, or coerce with a default) in `identify_mutation_candidates`.
4. **ml-battleground-retrain run 202** — step exits 1 after the Discord payload heredoc; the retrain path itself logged no exception, so the failure is the notify/commit tail. Needs the step-level log to confirm; do not patch the trainer on this evidence.
5. **hc-parity run 38 (2026-12-07)** — exits 1 right after `::warning::dashboard_data.json fetch failed — parity test may not run`; the guard warns then still fails. Fix: make the parity test exit 0 with `skipped` when the dashboard payload is unreachable, or fetch it from the artifact rather than the live site.

## The 17 green runs that logged a real error (masked by `|| echo ...`)

| workflow | traceback count | first emitted error |
|---|---|---|
| `ab_analysis.yml` | tb=1 | 0_ab-analysis.txt: ERROR: /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/audit_dashboard/data/dashboard_data.json |
| `alpha-engine-fast.yml` | tb=0 | 0_alpha-fast.txt: ##[error]All premiumIndex endpoints failed (Binance fapi + Bybit) |
| `asterdex-paper-trading.yml` | tb=0 | 1_trade.txt: [ERROR] Klines fetch failed for BTCUSDT: HTTP Error 451: |
| `claude-gainer-tracker.yml` | tb=0 | 1_predict-and-track.txt: [ERROR] No training data available at all |
| `copy-trader-intelligence.yml` | tb=0 | 0_copy-trader-scan.txt: [ERROR] Could not fetch ticker data |
| `data-pipeline-test.yml` | tb=0 | 0_test-data-sources.txt: ERROR:data_fetcher_enhanced:binance: All 5 attempts failed |
| `deploy-vetted-picks.yml` | tb=0 | 0_deploy-vetted-picks.txt: ERROR:__main__:Error sending to Discord: No module named 'numpy' |
| `fc-crypto-pro.yml` | tb=0 | 0_fc-crypto-pro.txt: [ERROR] Dashboard not found: /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/battleground/dat |
| `feature-signals-hourly.yml` | tb=0 | 0_emit.txt: ##[error]All premiumIndex endpoints failed (Binance fapi + Bybit) |
| `forward-signal-scanner.yml` | tb=0 | 0_scan.txt: [ERROR] Loading MLEnsembleStrategy: name 'nn' is not defined |
| `genome-daily-pipeline.yml` | tb=0 | 0_deploy-to-ftp.txt: ##[error]FTPError: 530 Login authentication failed |
| `gha-failure-digest.yml` | tb=0 | 0_digest.txt: ##[error]Commit/push budget 360s exhausted before backoff; aborting` |
| `monthly-calibrator-refit.yml` | tb=1 |  |
| `strategy-exploration.yml` | tb=1 |  |
| `weekly-strategy-scorecard.yml` | tb=0 | 0_scorecard.txt: ERROR: All 8 push attempts failed |
| `worldclass-intelligence.yml` | tb=1 |  |
| `worldclass-pipeline.yml` | tb=2 |  |

Classes inside that list: provider/endpoint outages (Binance `premiumIndex` + Bybit both dead; Binance HTTP 451 for a US-hosted runner), missing Python deps (`numpy` for Discord in deploy-vetted-picks, `mysql` for onchain analytics), missing secrets/env (`NANSEN_API_KEY`, Discord webhook), FTP `530 Login authentication failed` (genome-daily-pipeline deploy-to-ftp), MySQL `Access denied for user 'ejaguiar1_stocks'@'4.155.221.112'` (worldclass-pipeline), missing data files (`audit_dashboard/data/dashboard_data.json`, `battleground/data/baby_strats_dashboard.json`), `ValueError: min() arg is an empty sequence` in `tools/futures_param_sweep.py:236` (strategy-exploration), `name 'nn' is not defined` in MLEnsembleStrategy (forward-signal-scanner), and push-budget exhaustion inside an otherwise-green run (gha-failure-digest, weekly-strategy-scorecard).

## The zip you pointed at

`C:/Users/zerou/Downloads/logs_130362068746.zip` is 9,801 B and contains **2 entries only**: `0_execute-challenge.txt` (43,660 B, 464 lines) and `execute-challenge/system.txt` (618 B). It is the `2hour_challenge` job log for a run that was **cancelled** (`##[error]The operation was canceled` at 03:50:04Z — the same run the corpus records as `cancelled`). Nothing else in it is an error. That workflow's latest schedule run is now **success** (run 48058495308), so this download is stale and needs no action.

## Corrections to earlier statements in this cycle

- `db-freshness-guardian` is green now (run 4454, success) — yesterday's RED was genuine staleness and has cleared; do not carry it as a standing failure.
- `gha-quality-framework` (68.75% historical failure) latest run is green; the gate suspicion is closed.
- `gha-skipped-run-gate` failure is our own API-quota exhaust, not a skipped-run finding.
