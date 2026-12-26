# Tick T370 - badge batch 65 (8 rows adjudicated: 7 GREEN_VERIFIED, 1 FAILURE_VISIBLE)

- Repo: eltonaguiar/findtorontoevents_antigravity.ca
- Time: 2026-12-25 21:05 EST (2026-12-26 02:05Z)
- Method: GitHub REST API was answering normally this tick (`/rate_limit` core remaining 4653), so each run id was resolved from that workflow's OWN `gh run list --workflow <file>` and each log read with `gh run view <id> --log`. Every quoted line below is timestamped runtime output; ANSI-coloured echoed `run:` blocks were rejected (they carry `\x1b[36;1m`).
- Rows continue the alphabetical walk after full-suite-timing (batch 64): funding-rate-collector, futures-agent, fx-cost-overlap, gainer-predictor, gate-config-emit, genome-daily-pipeline, genome-evolution, genome-price-integrity-guard.
- Criteria: GREEN_VERIFIED = run success + substantive output or a real effect + no masked failure; SILENT_FAILURE = green run that swallows a real error in a live path; BY_DESIGN = the workflow cannot run by construction; FAILURE_VISIBLE = the badge is red and the log says why.

## Verdicts

### 1. funding-rate-collector - run 51873390358 (schedule, success, 2026-12-26T00:50Z) - GREEN_VERIFIED (with notes)
```
2026-12-26T00:51:29.0522680Z   BTCUSDT   OK    source=okx      +3    rows  total=1015   span=2026-04-16 .. 2026-12-26
2026-12-26T00:51:30.3048406Z   BNBUSDT 1797408000000: mark price fetch failed; skipping row
```
Notes: the Binance mark-price leg failed 115 times (5 symbols x 23 rows) so those rows were skipped, but the OKX fallback still returned data for all 5 symbols and the archive gained +3 rows each (total 1015, span 2026-04-16..2026-12-26). Degraded source, not a swallowed failure - the skip is printed per row.

### 2. futures-agent - run 51860969914 (schedule, success, 2026-12-25T22:59Z) - GREEN_VERIFIED (with notes)
```
2026-12-25T23:00:25.5321561Z Binance Futures ping failed — BINANCE_FUTURES_DISABLED=True for this session
2026-12-25T23:00:28.0351015Z   Loaded 17 symbols
2026-12-25T23:00:28.1618519Z Futures agent: 0 quality picks from 3 raw
2026-12-25T23:00:28.1643443Z ##[warning]FUTURES emitter produced 0 QUALITY picks from 3 raw on healthy data (15/15 symbols loaded) — all raw picks rejected by curation gate (confidence>=0.50 AND risk_reward>=1.15 AND eli...
```
Notes: data was healthy (15/15 contracts + SPY/VIX loaded), all 4 strategies ran, 3 raw picks, 0 passed curation. The zero is surfaced as a `::warning`, so it is loud, not silent. Binance Futures is disabled for this session, so no exchange-side order data was involved. Worth watching: futures pick volume is zero every run.

### 3. fx-cost-overlap - run 51811224206 (schedule, success, 2026-12-25T16:01Z) - GREEN_VERIFIED
```
2026-12-25T16:02:38.3402569Z PASS healthy: REPRESENTATIVE (expected REPRESENTATIVE) - n=40>= 30, distinct=40, max_run=1, median=1.546bp<=8.0bp, IQR/median=0.143<=0.5
2026-12-25T16:02:38.4158961Z === BLOCKED_NO_REPRESENTATIVE_SESSION (OFF_SESSION_OUTSIDE_OVERLAP) ===
2026-12-25T16:02:38.4163475Z strategy chain: NOT RUN - status BLOCKED_NO_REPRESENTATIVE_SESSION (OFF_SESSION_OUTSIDE_OVERLAP)
```
Notes: self-test 7/7 PASS; the sampling window was outside the 13:00-16:00 UTC overlap so the run correctly wrote a BLOCKED artifact with the reason instead of pretending to sample. `Push failed on attempt 1` was a rebase race, not the verdict - the terminal line is `2026-12-25T16:02:51.3781990Z Pushed successfully on attempt 2`.

### 4. gainer-predictor - run 51875696116 (schedule, success, 2026-12-26T01:11Z) - GREEN_VERIFIED (with notes)
```
2026-12-26T01:22:42.1153062Z   Scored 50 pairs successfully.
2026-12-26T01:23:10.6272978Z   [WARN] Geo-blocked (HTTP 451): https://api.binance.com/api/v3/ticker/24hr
```
Notes: 50 pairs scored, 16 high-score candidates, 20/20 buy picks actionable, payload committed and pushed (`Pushed successfully on attempt 2`). The HTTP 451 warnings are the Binance geo-block for a subset of symbols; scoring still completed, so it is degraded-source noise rather than a masked failure.

### 5. gate-config-emit - run 51729448807 (schedule, success, 2026-12-25T05:07Z) - GREEN_VERIFIED
```
2026-12-25T05:08:43.1147740Z gate_config.json written: audit_dashboard/data/gate_config.json
2026-12-25T05:08:43.1148442Z   gates: 18  active: 14  shadow: 4  disabled: 0
2026-12-25T05:08:50.2647976Z Pushed successfully on attempt 1
```
Notes: real artifact regenerated and pushed; no error lines.

### 6. genome-daily-pipeline - run 51871002985 (schedule, success, 2026-12-26T00:29Z) - GREEN_VERIFIED (with notes)
```
2026-12-26T00:31:49.3095700Z [INFO] Generated 300146 strategy combinations
2026-12-26T00:33:34.7449837Z [OK] Saved 150 quality scores to results/quality_scores.json
2026-12-26T00:34:03.6760667Z   [INFO] 15 signals passed quality threshold (70.0)
2026-12-26T00:34:03.6762508Z   [INFO] Selected 10 final picks after diversification
2026-12-26T00:39:06.2690638Z Promotion gate completed
2026-12-26T00:39:06.2691270Z Production candidates: 0
2026-12-26T00:39:38.4813496Z 🎉 Sync complete. Saving current server state to "/findtorontoevents.ca/genome/.ftp-deploy-sync-state.json"
```
Notes: three jobs, real work end to end (permutations, quality scoring, picks, promotion gate, FTPS deploy of 18 changed files). Bybit is CloudFront-blocked from the runner (`403 Forbidden ... block access from your country`) but the binanceus fallback downloaded all 9 datasets. The 26 `/home/runner/.../genome/dna_*.py` lines in quality-scoring are DeprecationWarning path echoes, not errors. Deploy writes to two server-dirs (`/findtorontoevents.ca/genome/` and `/tdotevent.ca/genome/`) - recorded, not filed.

### 7. genome-evolution - run 50593120002 (schedule, success, 2026-12-20T06:49Z) - GREEN_VERIFIED (with notes)
```
2026-12-20T09:45:00.7308970Z     1  hurst__any_g0                                         2.094   46.4    2.280     39.81     117  seed
2026-12-20T09:45:00.7322831Z   Registered 20 strategies in portfolio DB: /home/eaguiar2015/runner-b/_work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/quant_lab/genome_results/genome.db
```
Notes: weekly (Sunday 06:45 UTC); 10 generations x 40 population ran, top-20 persisted, 20 strategies registered, pushed on attempt 1. `Warning: you are leaving 152 commits behind` is the self-hosted runner's checkout resetting to origin/main (gx10, `runner-b`), not lost work. The most recent run overall is a push-triggered failure (2026-12-24), which is not this scheduled row.

### 8. genome-price-integrity-guard - scheduled run 50737969527 (2026-12-21T05:48Z) - FAILURE_VISIBLE
```
2026-12-21T07:04:27.6377590Z closed_picks.json                             4h  1421  1414   2.7%   15.78    99  73.4%  STALE_99_BARS
2026-12-21T07:04:27.6401286Z   - closed_picks.json: 2.7% within 1%, median offset 99 bars, mad 15.78%  (baselined)
2026-12-21T07:04:27.6515360Z ##[error]Process completed with exit code 2.
```
The guard did its job on two pick files (`closed_picks.json`, `mega_mutation_picks.json`, both 99-bar stale entries from the pre-fix tracker). Open defect: the same two verdicts print `(baselined)` yet the process exited 2, while a manual dispatch on 2026-12-22 (run 51191897445) with the identical STALE_99_BARS verdicts exited 0 - so `--fail-on-bad` and `tools/genome_price_integrity_baseline.json` disagree across runs. Also note every price endpoint failed in both runs (Binance 451, cryptocompare 401 Unauthorized), so the sweep is comparing against stored ledger prices only. Next scheduled run: Monday 2026-12-28 05:43 UTC.

## Summary
- 7 GREEN_VERIFIED (funding-rate-collector, futures-agent, fx-cost-overlap, gainer-predictor, gate-config-emit, genome-daily-pipeline, genome-evolution), 1 FAILURE_VISIBLE (genome-price-integrity-guard).
- Recurring environmental cause across the batch: Binance/Bybit geo-blocks (HTTP 451 / CloudFront 403) on GitHub-hosted runners; every workflow affected had a working fallback (okx, binanceus, data-api.binance.vision) except the price-integrity guard, which has only cryptocompare (401).
- Not done: no merge, no PR comment, no workflow change, no new issue, no meta.json verdict promotion.
