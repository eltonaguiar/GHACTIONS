# Tick T379 - badge batch 74

Run time: 2026-12-26 02:06 EST (2026-12-26 07:06Z)
Scope: 8 workflow rows, alphabetical continuation after `monthly-calibrator-refit` (batch 73).
Verdicts: 5 GREEN_VERIFIED, 1 GREEN_NOOP, 1 GREEN_HOLLOW, 1 GREEN_VERIFIED (warnings only).
Method: run id resolved per workflow from its own `gh run list --workflow <file> --branch main`; every log read with `gh run view <id> --log`; only timestamped runtime lines quoted (echoed `run:` blocks rejected).

| workflow | run id | verdict |
|---|---|---|
| monthly-tournament | 46595792290 | GREEN_HOLLOW |
| multi-asset-scanner | 51911160894 | GREEN_VERIFIED (finding) |
| mutation-analysis-report | 50743641133 | GREEN_VERIFIED |
| mutation-lab | 51910549638 | GREEN_VERIFIED |
| mutation-lifecycle-runner | 51901829885 | GREEN_NOOP (dry-run by design) |
| mysql-stale-picks-resolver | 51896792422 | GREEN_VERIFIED (finding) |
| mysql-trading-sync | 51912396902 | GREEN_VERIFIED |
| news-video-healthcheck | 51612107165 | GREEN_VERIFIED (warnings) |

## monthly-tournament - 46595792290 - GREEN_HOLLOW
- Latest main run is the monthly schedule of 2026-12-01 (next: 2027-01-01). Job conclusion: success.
- Runtime evidence: `2026-12-01 07:07:49,395 [MegaTournament] INFO   1000 mutations × 33 symbols = 33000 backtests`; `2026-12-01 07:07:49,438 [MegaTournament] INFO Generated 1000 mutations from 12 seeds`; 33 × `2026-12-01 07:07:5x,xxx [MegaTournament] WARNING   ✗ <SYMBOL>: No data` (ETH, BNB, BTC, XRP, AVAX, SOL, DOGE, ADA, ... ENA); `2026-12-01 07:07:59,834 [MegaTournament] ERROR No market data fetched — aborting`; `2026-12-01T07:07:59.9402654Z No changes to commit`.
- Finding: zero of 33 symbols fetched data and the tournament aborted, yet the step exited 0 - the workflow's `python ... || { echo "Tournament script failed, trying fallback..."; python ...; }` fallback never fired (no runtime fallback line), and the commit step then found nothing. The green badge covers a run that produced no backtests and no results file. Two defects: the abort path does not exit non-zero, and the data fetch fails for every symbol (Binance market data unavailable/blocked from the runner). Also note the run is 25 days old - the badge has shown green since 2026-12-01 with nothing behind it.

## multi-asset-scanner - 51911160894 - GREEN_VERIFIED (finding)
- Runtime evidence: `... 85/85 fetched`; `[FOREX] Scanning RSI-2 Mean Reversion... -> 2 picks`; `[FUTURES] Scanning EMA Stack Momentum... -> 10 picks`; `[COMMODITIES] Scanning COT Positioning (RSI + Seasonal)... -> 8 picks`; `2026-12-26T06:47:56.5218784Z   Total picks: 14`; `2026-12-26T06:47:56.5211172Z   [OK] Saved 14 picks to .../copy_trader_intel/data/multi_asset_picks.json`; `2026-12-26T06:47:58.4821865Z   Total after: 76`; `2026-12-26T06:47:58.4830731Z   Saved: .../alpha_engine/data/active_picks.json`; `2026-12-26T06:47:58.7545298Z [main adc7f24e] Auto-update 2026-12-26 06:47 UTC [skip ci]` (11 files changed, 2895 insertions(+), 2116 deletions(-)); `2026-12-26T06:48:07.0464019Z Pushed successfully on attempt 1`.
- Finding: `2026-12-26T06:47:56.5202136Z     [ERROR] futures_rsi2: cannot access local variable 'fut_info' where it is not associated with a value` - the Connors RSI-2 futures strategy crashes on an unbound local and contributes 0 picks, silently swallowed by the runner (job still green). Also `Binance Futures ping failed — BINANCE_FUTURES_DISABLED=True for this session`, so futures coverage this run is limited to what the disabled path allows.

## mutation-analysis-report - 50743641133 - GREEN_VERIFIED
- Weekly schedule; latest main run 2026-12-21. Runtime evidence: matrix rows such as `2026-12-21T06:32:27.8091324Z   ml_strategy_reviver                                         :   0.0% WR (5 trades) — Axis 4 candidate` (also orphan_emitter_bond 0.0%/5, fx_cot_extremes 0.0%/5, bond_scanner 0.0%/8, penny_stock_picks 6.7%/89, multi_asset_copytrader 20.5%/44); `2026-12-21T06:32:30.5922227Z Artifact mutation-analysis-aa61fa6c27e40b9b9e89204ec3e38d9bc023bbc4 has been successfully uploaded! Final size is 1941 bytes. Artifact ID is 17413433364`.
- Artifact-only workflow: it uploads `mutation_artifacts/` (4 files, 90-day retention) and does not commit; nothing to push. The 1941-byte artifact is small but contains the full report + compatibility matrix by design.

## mutation-lab - 51910549638 - GREEN_VERIFIED
- Runtime evidence: `2026-12-26T06:41:07.7634877Z Scout complete: 8 winners, 9 losers`; `2026-12-26T06:41:34.3093358Z Invert complete: 1/4 passed quality gates` (BTCUSDT), `2026-12-26T06:41:36.9923946Z Invert complete: 2/4 passed quality gates` (ETHUSDT), `2026-12-26T06:41:51.1995908Z Invert complete: 3/4 passed quality gates` (SOLUSDT); `2026-12-26T06:42:49.4073755Z [main 8f4f427] Mutation Lab: evolution 2026-12-26 06:42 UTC [skip ci]` (2 files changed, 265 insertions(+), 305 deletions(-)); `2026-12-26T06:42:50.5107207Z Pushed successfully on attempt 1`.
- Note: the push output carries `remote: GitHub found 2 vulnerabilities on eltonaguiar/findtorontoevents_antigravity.ca's default branch (2 high)` - dependabot, not caused by this workflow, but it rides every push.

## mutation-lifecycle-runner - 51901829885 - GREEN_NOOP (dry-run by design)
- Runtime evidence: `2026-12-26T05:17:30.6838485Z applied:      False`; `2026-12-26T05:17:30.6838693Z counts: promote=0 kill=0 stale_expire=3573 flag_artifact=0 hold=990 already_terminal=0`; `Stale-expire (age >= 30d, no own picks): 3573 mutations`.
- By design: the workflow comments say schedule = dry-run only; writes need `workflow_dispatch` with `apply=true` and repo variable `MUTATION_LIFECYCLE_ENABLED=1`. Consequence: 3573 stale mutations and 990 holds are evaluated every day but never applied on the schedule - the apply path has no scheduled cadence.

## mysql-stale-picks-resolver - 51896792422 - GREEN_VERIFIED (finding)
- Runtime evidence: `2026-12-26T04:29:33Z [INFO] Mode: APPLY | max_age_days=30 | batch_size=500`; per-pick resolutions (`[INFO] Pick sig_... | LONG BTC-USD | entry=63308.0200 exit=63561.0547 pnl=0.40% → LOSS`); `2026-12-26T04:30:11.8516367Z 2026-12-26T04:30:11Z [INFO] Committed 342 updates to MySQL`.
- Finding: the post-step guard that is supposed to fail the run when stale picks were only previewed reads `${RUNNER_TEMP}/resolver_dryrun.log`, and that file is written only in the DRY_RUN branch (`... | tee "${RUNNER_TEMP}/resolver_dryrun.log"`). In APPLY mode the file does not exist, so the guard always prints `2026-12-26T04:30:11.9953799Z No stale picks to resolve on this scheduled run.` - even though 342 picks were just updated. The check (#2310) is blind to the mode it now runs in.
- Caveat (data quality): several resolved exit prices look wrong by orders of magnitude - `[INFO] Pick sig_20260224_223840_AUD-USD | LONG AUD-USD | entry=0.7058 exit=0.0157 pnl=-97.78% → LOSS`, `funding_rate_arb::CYBERUSDT::... | LONG CYBERUSDT | entry=0.2180 exit=0.0001 pnl=-99.96%`, `ml_enhanced_ARBUSDT_1h_D_ensemble_stack::... | entry=0.0910 exit=0.0008 pnl=-99.17%`. A wrong-scale last price is being written into PnL for these picks.
- Noise: repeated yfinance failures for FX symbols (`[ERROR] $USD-JPY: possibly delisted; no timezone found`, `[ERROR] ['EUR-USD']: Data doesn't exist for startDate = ..., endDate = ...`).

## mysql-trading-sync - 51912396902 - GREEN_VERIFIED
- Runtime evidence: `Mode: APPLY`; `2026-12-26T07:02:30.8076821Z   TOTAL: 0 rows`; `2026-12-26T07:02:30.8078424Z   ✅ 0 rows updated across 0 rules`; `2026-12-26T07:02:30.8079882Z   ✅ All statuses are now canonical!`; final distribution `TIME_EXIT : 147,097`, `TP_HIT : 8,453`, `LOST : 7,065`, `SL_HIT : 4,397`, `EXPIRED : 2,545`, `OPEN : 2,362`.
- Nothing to standardize this run (all statuses already canonical) - a legitimate no-write, not a masked failure. Observation: `[WARNING] THRESHOLD FREEZE ACTIVE until 2026-08-18` still prints on 2026-12-26, i.e. the freeze end date in config is in the past but the freeze is still enforced.

## news-video-healthcheck - 51612107165 - GREEN_VERIFIED (warnings)
- Latest main run 2026-12-24 15:12 (schedule). Runtime evidence: `[OK] CBC News uploads: Uploads from CBC News`; `[OK] CP24 (external: https://www.cp24.com/video/live)`; `2026-12-24T15:12:48.3187834Z   Results: 8 OK, 9 warnings, 0 failures`; `2026-12-24T15:12:48.3185038Z   [WARN] Sky News live stream: HTTP 404`.
- Finding: all 9 configured live-stream URLs return HTTP 404 - Sky News, Al Jazeera, France 24, DW, NHK World, Euronews, TRT World, WION, India Today. The check classifies them as warnings, so the badge stays green while 9/17 channels are dead. Either the URLs rotted or the runner is blocked; either way the list needs a refresh and the 404s should be visible in the summary (they are listed, but not gating).
