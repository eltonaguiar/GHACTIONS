# Executive summary - full workflow coverage (2026-12-24T22:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 454 (404 active, 50 disabled). Reviewable: 450 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 322; of those not green: 21
- scheduled `backtest-and-deploy.yml` RED run 51665714581 FAILURE
- scheduled `claudes-test-portfolios.yml` PENDING run 51677473844 IN_PROGRESS
- scheduled `crypto-winner-scan.yml` RED run 51641645660 FAILURE
- scheduled `deploy-battleground-ftp.yml` RED run 51675381048 FAILURE
- scheduled `forward-observations-ingest.yml` RED run 51646137257 FAILURE
- scheduled `gainer-predictor.yml` PENDING run 51675871788 IN_PROGRESS
- scheduled `gha-log-archive.yml` PENDING run 51677495672 IN_PROGRESS
- scheduled `live-monitor-refresh.yml` RED run 51672530759 FAILURE
- scheduled `live_spike_trading.yml` PENDING run 51676105469 IN_PROGRESS
- scheduled `pead-shadow-collector.yml` PENDING run 51676393215 IN_PROGRESS
- scheduled `pod-h201-forward-clock.yml` PENDING run 51677581467 IN_PROGRESS
- scheduled `qa-market-validation.yml` PENDING run 51675639457 IN_PROGRESS
- scheduled `sec-edgar-fetch.yml` RED run 51592214982 FAILURE
- scheduled `signal-integrator.yml` PENDING run 51677475076 IN_PROGRESS
- scheduled `sports-clv-closing-capture.yml` PENDING run 51677542410 IN_PROGRESS
- scheduled `statistical_validation.yml` RED run 51475305554 FAILURE
- scheduled `taste-profile-scan.yml` CANCELLED run 50577102292 CANCELLED
- scheduled `torontoevent-backtest-and-deploy.yml` RED run 51673616137 FAILURE
- scheduled `torontoevent-deploy-riseoftheclaw.yml` PENDING run 51677608920 IN_PROGRESS
- scheduled `torontoevent-rapid-validation.yml` RED run 51674472364 FAILURE
- scheduled `torontoevent-spike-scanner.yml` RED run 51675279122 FAILURE
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 399 |
| RED | 16 |
| PENDING | 12 |
| SKIPPED | 1 |
| CANCELLED | 5 |
| NO MAIN RUN | 14 |
| NEVER RAN | 3 |

End-to-end reviewed: **424 of 450** (green, or non-green with an established cause). Still needing a log read: **26**.

## Changes since the previous check

- new RED: 10 - backtest-and-deploy.yml, db-sync-to-mirror.yml, deploy-battleground-ftp.yml, deploy-fc-api-hotfix.yml, deploy-findcryptopairs-ftp.yml, live-monitor-refresh.yml, ops-ftp-get.yml, torontoevent-backtest-and-deploy.yml
- turned GREEN: 23 - actions-failure-guardian.yml, alpha-engine-daily-picks.yml, alpha-engine-live.yml, ci.yml, conflict-marker-check.yml, deploy-competition-to-site.yml, fix-survival.yml, genome-daily-pipeline.yml
- newly pending: 9

## Active scheduled workflows needing attention: 18 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `backtest-and-deploy.yml` | WS_CLASS | 43384 |
| RED | `crypto-winner-scan.yml` | NEEDS_LOG | - |
| RED | `deploy-battleground-ftp.yml` | NEEDS_LOG | - |
| RED | `forward-observations-ingest.yml` | NEEDS_LOG | - |
| RED | `live-monitor-refresh.yml` | NEEDS_LOG | - |
| RED | `sec-edgar-fetch.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| RED | `torontoevent-backtest-and-deploy.yml` | NEEDS_LOG | - |
| RED | `torontoevent-rapid-validation.yml` | WS_CLASS | 43384 |
| PENDING | `claudes-test-portfolios.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `gha-log-archive.yml` | RESTORED | 43384 |
| PENDING | `pead-shadow-collector.yml` | NEEDS_LOG | - |
| PENDING | `pod-h201-forward-clock.yml` | NEEDS_LOG | - |
| PENDING | `qa-market-validation.yml` | NEEDS_LOG | - |
| PENDING | `signal-integrator.yml` | NEEDS_LOG | - |
| PENDING | `torontoevent-deploy-riseoftheclaw.yml` | LOW_IMPACT | 7740 |
| CANCELLED | `taste-profile-scan.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 3 - `live_spike_trading.yml`, `sports-clv-closing-capture.yml`, `torontoevent-spike-scanner.yml`

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_dynamic-runner-template.yml` owner=unassigned latest=FAILURE run=48568263125
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `ci-tests.yml` owner=unassigned latest=IN_PROGRESS run=51675816598
- `claudes-test-portfolios.yml` owner=unassigned latest=IN_PROGRESS run=51677473844
- `crypto-winner-scan.yml` owner=unassigned latest=FAILURE run=51641645660
- `deploy-battleground-ftp.yml` owner=unassigned latest=FAILURE run=51675381048
- `deploy-fc-api-hotfix.yml` owner=unassigned latest=FAILURE run=51675674245
- `deploy-findcryptopairs-ftp.yml` owner=unassigned latest=FAILURE run=51676439505
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `forward-observations-ingest.yml` owner=unassigned latest=FAILURE run=51646137257
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=51675871788
- `live-cache-header-guard.yml` owner=unassigned latest= run=None
- `live-monitor-refresh.yml` owner=unassigned latest=FAILURE run=51672530759
- `live_spike_trading.yml` owner=unassigned latest=IN_PROGRESS run=51676105469
- `ops-ftp-get.yml` owner=unassigned latest=FAILURE run=51666555590
- `pead-shadow-collector.yml` owner=unassigned latest=IN_PROGRESS run=51676393215
- `pod-h201-forward-clock.yml` owner=unassigned latest=IN_PROGRESS run=51677581467
- `qa-market-validation.yml` owner=unassigned latest=IN_PROGRESS run=51675639457
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `sec-edgar-fetch.yml` owner=unassigned latest=FAILURE run=51592214982
- `signal-integrator.yml` owner=unassigned latest=IN_PROGRESS run=51677475076
- `taste-profile-scan.yml` owner=unassigned latest=CANCELLED run=50577102292
- `torontoevent-backtest-and-deploy.yml` owner=unassigned latest=FAILURE run=51673616137

## Workflow class with an unresolved mechanism (needs runner access)

- 3 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: backtest-and-deploy.yml, db-sync-to-mirror.yml, torontoevent-rapid-validation.yml

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-24T00:41:15Z `statistical_validation.yml` run 51475305554
- 2026-12-24T13:12:38Z `sec-edgar-fetch.yml` run 51592214982
- 2026-12-24T15:10:09Z `auto-shutdown-monitor.yml` run 51611760049
- 2026-12-24T18:13:50Z `crypto-winner-scan.yml` run 51641645660
- 2026-12-24T18:42:54Z `forward-observations-ingest.yml` run 51646137257
- 2026-12-24T20:57:19Z `backtest-and-deploy.yml` run 51665714581
- 2026-12-24T21:03:17Z `ops-ftp-get.yml` run 51666555590
- 2026-12-24T21:45:43Z `live-monitor-refresh.yml` run 51672530759
- 2026-12-24T21:53:41Z `torontoevent-backtest-and-deploy.yml` run 51673616137
- 2026-12-24T21:54:45Z `db-sync-to-mirror.yml` run 51673757121
- 2026-12-24T22:00:09Z `torontoevent-rapid-validation.yml` run 51674472364
- 2026-12-24T22:05:43Z `torontoevent-spike-scanner.yml` run 51675279122
- 2026-12-24T22:06:28Z `deploy-battleground-ftp.yml` run 51675381048
- 2026-12-24T22:08:33Z `deploy-fc-api-hotfix.yml` run 51675674245
- 2026-12-24T22:14:00Z `deploy-findcryptopairs-ftp.yml` run 51676439505

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `torontoevent-backtest-and-deploy.yml` run 51671591452 2026-12-24T21:38:56Z branch=main - class NEEDS_LOG
- `deploy-fc-api-hotfix.yml` run 51672088062 2026-12-24T21:42:31Z branch=main - class NEEDS_LOG
- `live-monitor-refresh.yml` run 51672530759 2026-12-24T21:45:43Z branch=main - class NEEDS_LOG
- `deploy-findcryptopairs-ftp.yml` run 51672702175 2026-12-24T21:46:57Z branch=main - class NEEDS_LOG
- `ci-tests.yml` run 51672936963 2026-12-24T21:48:42Z branch=fc/save-loop-and-api-efficiency - class NEEDS_LOG
- `deploy-health-watchdog.yml` run 51673369831 2026-12-24T21:51:54Z branch=main - class NEEDS_LOG
- `torontoevent-backtest-and-deploy.yml` run 51673616137 2026-12-24T21:53:41Z branch=main - class NEEDS_LOG
- `db-sync-to-mirror.yml` run 51673757121 2026-12-24T21:54:45Z branch=main - class WS_CLASS
- `torontoevent-rapid-validation.yml` run 51674472364 2026-12-24T22:00:09Z branch=main - class WS_CLASS
- `ci-tests.yml` run 51674741392 2026-12-24T22:01:58Z branch=fix/transient-runner-cleanup-tdotevent - class NEEDS_LOG
- `deploy-battleground-ftp.yml` run 51675381048 2026-12-24T22:06:28Z branch=main - class NEEDS_LOG
- `deploy-fc-api-hotfix.yml` run 51675674245 2026-12-24T22:08:33Z branch=main - class NEEDS_LOG
- `daily_runs.yml` run 51675919177 2026-12-24T22:10:18Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `dna_strategy_pipeline.yml` run 51675920729 2026-12-24T22:10:19Z branch=fix/worktree-rm-guard - class DATA_EMPTY_FILTER
- `peer-claim-verification.yml` run 51675922247 2026-12-24T22:10:20Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `gate-config-emit.yml` run 51675923776 2026-12-24T22:10:20Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `daily-miracle-scan.yml` run 51675926636 2026-12-24T22:10:21Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `genome-evolution.yml` run 51675925348 2026-12-24T22:10:21Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `ml-strategy-reviver.yml` run 51675928099 2026-12-24T22:10:22Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `regime-detector.yml` run 51675930553 2026-12-24T22:10:23Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `quan-engine-live.yml` run 51675929321 2026-12-24T22:10:23Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `smart-money-tracker.yml` run 51675931924 2026-12-24T22:10:24Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `strategy-health-monitor.yml` run 51675933398 2026-12-24T22:10:24Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `forward-test-new-strategies.yml` run 51675934770 2026-12-24T22:10:25Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `incidents-enhancements-nightly.yml` run 51675936314 2026-12-24T22:10:26Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `cross-db-audit.yml` run 51675937912 2026-12-24T22:10:26Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `ml-health-monitor.yml` run 51675939734 2026-12-24T22:10:27Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `multi-asset-scanner.yml` run 51675940931 2026-12-24T22:10:28Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `deals-refresh.yml` run 51675942163 2026-12-24T22:10:28Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `php52-gate.yml` run 51675943526 2026-12-24T22:10:29Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `gha-scan-job.yml` run 51675946899 2026-12-24T22:10:30Z branch=fix/worktree-rm-guard - class BY_DESIGN_IDLE
- `schema-drift-audit.yml` run 51675945445 2026-12-24T22:10:30Z branch=fix/worktree-rm-guard - class FIXED_VERIFIED
- `gha-skipped-run-gate.yml` run 51675948214 2026-12-24T22:10:31Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `hourly-master-picks.yml` run 51675949490 2026-12-24T22:10:32Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `quick-guess-ml.yml` run 51675951096 2026-12-24T22:10:32Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `regime-terminal.yml` run 51675952693 2026-12-24T22:10:33Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `validate-hf-asset-class.yml` run 51675955600 2026-12-24T22:10:34Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `strategy-hub-db-publish.yml` run 51675954366 2026-12-24T22:10:34Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `forex-smart-picks.yml` run 51675956929 2026-12-24T22:10:35Z branch=fix/worktree-rm-guard - class WS_CLASS
- `live_trading_canada.yml` run 51675958444 2026-12-24T22:10:35Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `daily-prices-yf-refresh.yml` run 51675959792 2026-12-24T22:10:36Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `etf-agent.yml` run 51675961148 2026-12-24T22:10:37Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `populate-alpha-macro-daily.yml` run 51675962639 2026-12-24T22:10:37Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `torontoevent-deploy-competition.yml` run 51675963985 2026-12-24T22:10:38Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `wsl-runner-manager.yml` run 51675965190 2026-12-24T22:10:38Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `ghcopilot-paper-monitor.yml` run 51675966476 2026-12-24T22:10:39Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `backfill-features.yml` run 51675967703 2026-12-24T22:10:40Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `live_spike_trading.yml` run 51675969254 2026-12-24T22:10:40Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `market_beating.yml` run 51675970733 2026-12-24T22:10:41Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `dna-mutation-cycle.yml` run 51675973671 2026-12-24T22:10:42Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `deploy-friendtracker.yml` run 51675972271 2026-12-24T22:10:42Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `ema-retracement-scan.yml` run 51675975077 2026-12-24T22:10:43Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `picks-now-live-pnl.yml` run 51675976524 2026-12-24T22:10:43Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `forward-observations-ingest.yml` run 51675977936 2026-12-24T22:10:44Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `alpha-verify-predictions.yml` run 51675979310 2026-12-24T22:10:45Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `live_tracker.yml` run 51675980424 2026-12-24T22:10:45Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `dxy-state-update.yml` run 51675981825 2026-12-24T22:10:46Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `refresh-top-movies.yml` run 51675983122 2026-12-24T22:10:46Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `etf-bond-scanner.yml` run 51675984434 2026-12-24T22:10:47Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `value_screener_weekly.yml` run 51675986152 2026-12-24T22:10:48Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `stocks-daily-stocksunify.yml` run 51675987652 2026-12-24T22:10:48Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `polymarket-signals.yml` run 51675988990 2026-12-24T22:10:49Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `growth-stock-screener-daily.yml` run 51675991911 2026-12-24T22:10:50Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `beta-portfolio-refresh.yml` run 51675990468 2026-12-24T22:10:50Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `crypto-ohlcv-refresh.yml` run 51675993341 2026-12-24T22:10:51Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `penny-skyrocket-runner.yml` run 51675994640 2026-12-24T22:10:51Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `etf-trend-forward-month-end.yml` run 51675996058 2026-12-24T22:10:52Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `secret-scan.yml` run 51675997519 2026-12-24T22:10:53Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `secret-rotation-reminder.yml` run 51675998933 2026-12-24T22:10:53Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `statistical_validation.yml` run 51676000442 2026-12-24T22:10:54Z branch=fix/worktree-rm-guard - class REAL_DATA_GUARD
- `master-automation-scheduler.yml` run 51676001898 2026-12-24T22:10:54Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `copy-trader-forward-test.yml` run 51676003233 2026-12-24T22:10:55Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `portfolio-trackers.yml` run 51676006225 2026-12-24T22:10:56Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `ml-staleness-watchdog.yml` run 51676004665 2026-12-24T22:10:56Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `weekly-scorecard.yml` run 51676007592 2026-12-24T22:10:57Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `forward-signal-scanner.yml` run 51676009753 2026-12-24T22:10:58Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `audit3-ledger.yml` run 51676011158 2026-12-24T22:10:58Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `pead-shadow-collector.yml` run 51676012655 2026-12-24T22:10:59Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `pick-monitor-30min.yml` run 51676014049 2026-12-24T22:11:00Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `torontoevent-deploy-live-monitor.yml` run 51676015487 2026-12-24T22:11:00Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `universe-expander.yml` run 51676017023 2026-12-24T22:11:01Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `hc-parity.yml` run 51676018657 2026-12-24T22:11:01Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `audit3-health.yml` run 51676020135 2026-12-24T22:11:02Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `strategy-exploration.yml` run 51676021794 2026-12-24T22:11:03Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `verification-tests.yml` run 51676023263 2026-12-24T22:11:03Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `swarm-janitor.yml` run 51676026220 2026-12-24T22:11:04Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `guard-bare-git-add.yml` run 51676024839 2026-12-24T22:11:04Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `ml-monthly-retrain.yml` run 51676028041 2026-12-24T22:11:05Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `equities-agent.yml` run 51676029376 2026-12-24T22:11:06Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `bestiejob-page-qa.yml` run 51676030435 2026-12-24T22:11:06Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `meme-scanner-v2.yml` run 51676031682 2026-12-24T22:11:07Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `ml-feedback-retrain.yml` run 51676032981 2026-12-24T22:11:08Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `ml-forward-test.yml` run 51676034034 2026-12-24T22:11:08Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `walk-forward-backtest.yml` run 51676035149 2026-12-24T22:11:09Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `fred-macro-refresh.yml` run 51676036461 2026-12-24T22:11:09Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `claude-gainer-short-term.yml` run 51676037678 2026-12-24T22:11:10Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `daily-top-picks-filter.yml` run 51676038846 2026-12-24T22:11:11Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `edge-stability-daily.yml` run 51676040491 2026-12-24T22:11:11Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `paper-pilot-daily.yml` run 51676042402 2026-12-24T22:11:12Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `pre-spike-scan.yml` run 51676044468 2026-12-24T22:11:12Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `alpha-gainer-capture.yml` run 51676046448 2026-12-24T22:11:13Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `audit-hourly-update.yml` run 51676048154 2026-12-24T22:11:14Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `kimi-goldmine-collector.yml` run 51676049729 2026-12-24T22:11:14Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `monthly-calibrator-refit.yml` run 51676051230 2026-12-24T22:11:15Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `recommended-portfolio.yml` run 51676052637 2026-12-24T22:11:16Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `sidecar-status-update.yml` run 51676054259 2026-12-24T22:11:16Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `ab_analysis.yml` run 51676057395 2026-12-24T22:11:17Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `2hour_challenge.yml` run 51676055742 2026-12-24T22:11:17Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `alpha-engine-live.yml` run 51676059059 2026-12-24T22:11:18Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `hoffman-tracker.yml` run 51676060388 2026-12-24T22:11:19Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `daily-feed-summary.yml` run 51676061733 2026-12-24T22:11:19Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `pick-funnel-nightly.yml` run 51676063121 2026-12-24T22:11:20Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `qa-market-validation.yml` run 51676064542 2026-12-24T22:11:20Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `tv-paper-tpsl-watchdog.yml` run 51676065982 2026-12-24T22:11:21Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `gha-job-census.yml` run 51676067582 2026-12-24T22:11:22Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `backup-verify.yml` run 51676069101 2026-12-24T22:11:22Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `tribunal-runtime-gate.yml` run 51676070746 2026-12-24T22:11:23Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `genome-daily-pipeline.yml` run 51676072092 2026-12-24T22:11:24Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `alpha-engine-daily-picks.yml` run 51676073708 2026-12-24T22:11:24Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `mysql-trading-sync.yml` run 51676076575 2026-12-24T22:11:25Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `daily-scrutiny-engine.yml` run 51676075093 2026-12-24T22:11:25Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `parquet-ingest.yml` run 51676078045 2026-12-24T22:11:26Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `signal-engine.yml` run 51676081196 2026-12-24T22:11:27Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `etf-forward-tracker.yml` run 51676079579 2026-12-24T22:11:27Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `stock-picks-writer.yml` run 51676082579 2026-12-24T22:11:28Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `fx-cost-overlap.yml` run 51676083898 2026-12-24T22:11:28Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `panel-filename-guard.yml` run 51676085173 2026-12-24T22:11:29Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `strategy-tribunal.yml` run 51676086685 2026-12-24T22:11:30Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `gha-quality-framework.yml` run 51676088171 2026-12-24T22:11:30Z branch=fix/worktree-rm-guard - class FIXED_MERGED
- `audit3-evidence.yml` run 51676089632 2026-12-24T22:11:31Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `luxalgo-signals.yml` run 51676091090 2026-12-24T22:11:31Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `buy-now-analysis.yml` run 51676092678 2026-12-24T22:11:32Z branch=fix/worktree-rm-guard - class WS_CLASS
- `mirror-site.yml` run 51676094086 2026-12-24T22:11:33Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `stocks-daily.yml` run 51676095553 2026-12-24T22:11:33Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `test-portfolios.yml` run 51676097062 2026-12-24T22:11:34Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `ueps-pick-runner.yml` run 51676098495 2026-12-24T22:11:34Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `ai-tournament-price-tracker.yml` run 51676100122 2026-12-24T22:11:35Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `h103-forward-logger.yml` run 51676102883 2026-12-24T22:11:36Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `guard-ops-workflows.yml` run 51676101496 2026-12-24T22:11:36Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `kalshi-snapshot.yml` run 51676104350 2026-12-24T22:11:37Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `conflict-marker-check.yml` run 51676105949 2026-12-24T22:11:37Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `db-freshness-guardian.yml` run 51676107459 2026-12-24T22:11:38Z branch=fix/worktree-rm-guard - class FIXED_PR
- `forward-ledger-sync.yml` run 51676108829 2026-12-24T22:11:39Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `forward-tracking-v2.yml` run 51676110233 2026-12-24T22:11:39Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `gha-failure-digest.yml` run 51676111522 2026-12-24T22:11:40Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `ml-feedback-loop.yml` run 51676113180 2026-12-24T22:11:41Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `outcome-resolver.yml` run 51676114346 2026-12-24T22:11:41Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `torontoevent-backtest-and-deploy.yml` run 51676116806 2026-12-24T22:11:42Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `schema-drift-watchdog.yml` run 51676115574 2026-12-24T22:11:42Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `torontoevent-deploy-riseoftheclaw.yml` run 51676118249 2026-12-24T22:11:43Z branch=fix/worktree-rm-guard - class LOW_IMPACT
- `signal-quality-monitor.yml` run 51676121261 2026-12-24T22:11:44Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `rapid-validation-CLAUDECODE_Feb152026.yml` run 51676119747 2026-12-24T22:11:44Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `hindsight-learner.yml` run 51676123927 2026-12-24T22:11:45Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `full-site-js-errors.yml` run 51676122608 2026-12-24T22:11:45Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `mega-mutation-tracker.yml` run 51676125249 2026-12-24T22:11:46Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `db-password-leak-guard.yml` run 51676128372 2026-12-24T22:11:47Z branch=fix/worktree-rm-guard - class BY_DESIGN_IDLE
- `mercury2-scan.yml` run 51676126753 2026-12-24T22:11:47Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `spy-data-refresh.yml` run 51676129664 2026-12-24T22:11:48Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `asterdex-paper-trading.yml` run 51676130834 2026-12-24T22:11:49Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `cftc-cot-refresh.yml` run 51676132157 2026-12-24T22:11:49Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `coinglass-scanner.yml` run 51676133604 2026-12-24T22:11:50Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `deploy-competition-to-site.yml` run 51676134901 2026-12-24T22:11:50Z branch=fix/worktree-rm-guard - class WS_CLASS
- `what-worked-insights.yml` run 51676137346 2026-12-24T22:11:51Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `momentum-tracker.yml` run 51676136190 2026-12-24T22:11:51Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `fc-crypto-pro.yml` run 51676138798 2026-12-24T22:11:52Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `audit-drift-telemetry.yml` run 51676141489 2026-12-24T22:11:53Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `forex-agent.yml` run 51676140033 2026-12-24T22:11:53Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `masking-policy-lint.yml` run 51676143135 2026-12-24T22:11:54Z branch=fix/worktree-rm-guard - class BY_DESIGN_IDLE
- `breakout-arena.yml` run 51676144429 2026-12-24T22:11:55Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `crypto-smart-picks.yml` run 51676145873 2026-12-24T22:11:55Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `db-sync-to-mirror.yml` run 51676147207 2026-12-24T22:11:56Z branch=fix/worktree-rm-guard - class WS_CLASS
- `overnight-mutations.yml` run 51676148550 2026-12-24T22:11:56Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `gainer-predictor.yml` run 51676149898 2026-12-24T22:11:57Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `audit3-denylist-watchdog.yml` run 51676151271 2026-12-24T22:11:57Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `hyro-daily.yml` run 51676152612 2026-12-24T22:11:58Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `live-monitor-refresh.yml` run 51676155179 2026-12-24T22:11:59Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `index-creator-content.yml` run 51676153852 2026-12-24T22:11:59Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `ml-gatekeeper-train-ab.yml` run 51676156632 2026-12-24T22:12:00Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `protected-path-guard.yml` run 51676159641 2026-12-24T22:12:01Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `monthly-tournament.yml` run 51676158143 2026-12-24T22:12:01Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `anti-overfit-gate.yml` run 51676161320 2026-12-24T22:12:02Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `hub-sync.yml` run 51676162596 2026-12-24T22:12:02Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `low-score-tracker.yml` run 51676164101 2026-12-24T22:12:03Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `ml-battleground-retrain.yml` run 51676165427 2026-12-24T22:12:04Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `ml-model-autotraining.yml` run 51676166864 2026-12-24T22:12:04Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `deploy-riseoftheclaw.yml` run 51676168218 2026-12-24T22:12:05Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `taste-profile-scan.yml` run 51676171310 2026-12-24T22:12:06Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `prediction-market-agents.yml` run 51676169745 2026-12-24T22:12:06Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `gha-workflow-audit.yml` run 51676172700 2026-12-24T22:12:07Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `deploy-fc-frontend.yml` run 51676174104 2026-12-24T22:12:07Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `model-picks-emission.yml` run 51676175430 2026-12-24T22:12:08Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `mysql-stale-picks-resolver.yml` run 51676177065 2026-12-24T22:12:09Z branch=fix/worktree-rm-guard - class OWNER_DECISION
- `non-crypto-ab-test.yml` run 51676178419 2026-12-24T22:12:09Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `strategy-performance-no-regression.yml` run 51676179970 2026-12-24T22:12:10Z branch=fix/worktree-rm-guard - class BY_DESIGN_IDLE
- `optimize-score-thresholds.yml` run 51676181447 2026-12-24T22:12:10Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `macd-rsi-m048-shadow-daily.yml` run 51676182899 2026-12-24T22:12:11Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `correlation-monitor.yml` run 51676184856 2026-12-24T22:12:12Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `mutation-lab.yml` run 51676186268 2026-12-24T22:12:13Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `portfolio-tracker.yml` run 51676187835 2026-12-24T22:12:13Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `tv-strategy-scanner.yml` run 51676190740 2026-12-24T22:12:14Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `torontoevent-goldmine-tracker.yml` run 51676189292 2026-12-24T22:12:14Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `baby-strat-forward-paper.yml` run 51676192175 2026-12-24T22:12:15Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `meme-scanner.yml` run 51676193722 2026-12-24T22:12:16Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `claude-gainer-tracker.yml` run 51676195043 2026-12-24T22:12:16Z branch=fix/worktree-rm-guard - class FIXED
- `worldclass-pipeline.yml` run 51676198383 2026-12-24T22:12:17Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `deploy-fte-integrations.yml` run 51676196621 2026-12-24T22:12:17Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `hyro-bridge-regen.yml` run 51676199980 2026-12-24T22:12:18Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `kimi-feb172026-live.yml` run 51676201489 2026-12-24T22:12:19Z branch=fix/worktree-rm-guard - class WS_CLASS
- `kimi-fetch-movies.yml` run 51676203069 2026-12-24T22:12:19Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `prune-strategy-performance.yml` run 51676204614 2026-12-24T22:12:20Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `traditional-test-portfolios.yml` run 51676206107 2026-12-24T22:12:21Z branch=fix/worktree-rm-guard - class WS_CLASS
- `sleeve-daily.yml` run 51676207451 2026-12-24T22:12:21Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `backtest-and-deploy.yml` run 51676208982 2026-12-24T22:12:22Z branch=fix/worktree-rm-guard - class WS_CLASS
- `robust-edge-miner.yml` run 51676211986 2026-12-24T22:12:23Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `backtest-trades-import.yml` run 51676210339 2026-12-24T22:12:23Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `hierarchical-bayes.yml` run 51676213643 2026-12-24T22:12:24Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `top-gainers-scan.yml` run 51676215542 2026-12-24T22:12:25Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `workflow-lint.yml` run 51676216918 2026-12-24T22:12:25Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `worldclass-intelligence.yml` run 51676218340 2026-12-24T22:12:26Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `alpha-weekly-validation.yml` run 51676219659 2026-12-24T22:12:26Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `continuous-improvement-monitor.yml` run 51676221371 2026-12-24T22:12:27Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `copy-trader-intelligence.yml` run 51676222799 2026-12-24T22:12:28Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `deploy-vetted-picks.yml` run 51676224160 2026-12-24T22:12:28Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `operator-review-today.yml` run 51676225696 2026-12-24T22:12:29Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `analyst-tracker.yml` run 51676227049 2026-12-24T22:12:29Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `crypto-ml-tracker.yml` run 51676228542 2026-12-24T22:12:30Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `refresh-creator-updates.yml` run 51676229980 2026-12-24T22:12:31Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `social-prediction-tracker.yml` run 51676231196 2026-12-24T22:12:31Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `honest-kill-switch.yml` run 51676232469 2026-12-24T22:12:32Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `crypto-intraday-sim.yml` run 51676233800 2026-12-24T22:12:32Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `penny-stock-picks.yml` run 51676235149 2026-12-24T22:12:33Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `strategy-health-report.yml` run 51676236452 2026-12-24T22:12:34Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `strategy-perf-by-class-rebuild.yml` run 51676238061 2026-12-24T22:12:34Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `_dynamic-runner-template.yml` run 51676239645 2026-12-24T22:12:35Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `alpha-quant-stack.yml` run 51676242553 2026-12-24T22:12:36Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `gha-queue-audit.yml` run 51676241198 2026-12-24T22:12:36Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `insider-trades-refresh.yml` run 51676245519 2026-12-24T22:12:37Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `incubator-pipeline.yml` run 51676244029 2026-12-24T22:12:37Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `mercury2-retrain.yml` run 51676246763 2026-12-24T22:12:38Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `php52-compat-lint.yml` run 51676249650 2026-12-24T22:12:39Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `mutation-lifecycle-runner.yml` run 51676248274 2026-12-24T22:12:39Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `hypothesis-registry-guard.yml` run 51676251244 2026-12-24T22:12:40Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `backfill.yml` run 51676252635 2026-12-24T22:12:40Z branch=fix/worktree-rm-guard - class DEFECT_OPEN
- `news-video-healthcheck.yml` run 51676254000 2026-12-24T22:12:41Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `dynamic-alpha-engine.yml` run 51676255153 2026-12-24T22:12:42Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `eq-forward-tracker.yml` run 51676256306 2026-12-24T22:12:42Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `strategy-funnel-hourly.yml` run 51676259042 2026-12-24T22:12:43Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `prediction-quality-tracker.yml` run 51676257729 2026-12-24T22:12:43Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `walkforward-gate.yml` run 51676260469 2026-12-24T22:12:44Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `alpha-engine-fast.yml` run 51676261934 2026-12-24T22:12:45Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `audit-impact-tracker.yml` run 51676263164 2026-12-24T22:12:45Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `ci.yml` run 51676266060 2026-12-24T22:12:46Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `incubator-strategies.yml` run 51676264683 2026-12-24T22:12:46Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `bt-backtest-trades-sync.yml` run 51676267483 2026-12-24T22:12:47Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `weekly_score_quartile_spread.yml` run 51676270636 2026-12-24T22:12:48Z branch=fix/worktree-rm-guard - class GUARD_OK
- `skyrocket-detector.yml` run 51676269083 2026-12-24T22:12:48Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `asset-class-freshness-watchdog.yml` run 51676271973 2026-12-24T22:12:49Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `daily-picks-snapshot.yml` run 51676273396 2026-12-24T22:12:49Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `quant-auditor-fast-pr.yml` run 51676275146 2026-12-24T22:12:50Z branch=fix/worktree-rm-guard - class BY_DESIGN_IDLE
- `stale-branch-cleanup.yml` run 51676277964 2026-12-24T22:12:51Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `realtime-challenge.yml` run 51676276508 2026-12-24T22:12:51Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `volatile-alt-scanner.yml` run 51676279315 2026-12-24T22:12:52Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `winner-pattern-scanner.yml` run 51676280810 2026-12-24T22:12:53Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `fix-battleground.yml` run 51676281958 2026-12-24T22:12:53Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `futures-agent.yml` run 51676283288 2026-12-24T22:12:54Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `autonomous_trading.yml` run 51676284673 2026-12-24T22:12:54Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `dashboard-pick-trader.yml` run 51676286162 2026-12-24T22:12:55Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `money-ready-registry-gate.yml` run 51676287551 2026-12-24T22:12:56Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `edge-decay-check.yml` run 51676288982 2026-12-24T22:12:56Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `riseoftheclaw-weekly-backtest.yml` run 51676290601 2026-12-24T22:12:57Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `smart-picks-tracker.yml` run 51676291976 2026-12-24T22:12:58Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `gha-health-audit.yml` run 51676293679 2026-12-24T22:12:58Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `meta-strategy.yml` run 51676296615 2026-12-24T22:12:59Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `alpha-engine-etf.yml` run 51676295076 2026-12-24T22:12:59Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `clean-ledger-v2-rebuild.yml` run 51676298333 2026-12-24T22:13:00Z branch=fix/worktree-rm-guard - class WS_CLASS
- `darwin-evolution.yml` run 51676299857 2026-12-24T22:13:01Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `db-sync-bidirectional.yml` run 51676301456 2026-12-24T22:13:01Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `quant-auditor-deep-nightly.yml` run 51676304591 2026-12-24T22:13:02Z branch=fix/worktree-rm-guard - class FIXED_MERGED
- `dynamic-universe.yml` run 51676302977 2026-12-24T22:13:02Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `check-streamer-status.yml` run 51676306105 2026-12-24T22:13:03Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `missed-opportunity-scan.yml` run 51676307563 2026-12-24T22:13:04Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `deploy-fc-api-hotfix.yml` run 51676309134 2026-12-24T22:13:04Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `obi-snapshot.yml` run 51676310749 2026-12-24T22:13:05Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `sec-edgar-fetch.yml` run 51676312224 2026-12-24T22:13:06Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `social_investigation.yml` run 51676313696 2026-12-24T22:13:06Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `strategy-forward-tester.yml` run 51676315161 2026-12-24T22:13:07Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `sustained-gainer-scan.yml` run 51676316660 2026-12-24T22:13:07Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `feed-health.yml` run 51676318179 2026-12-24T22:13:08Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `actions-failure-guardian.yml` run 51676319603 2026-12-24T22:13:09Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `funding-rate-collector.yml` run 51676321025 2026-12-24T22:13:09Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `ai-model-portfolios-daily.yml` run 51676322455 2026-12-24T22:13:10Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `audit-frontend-manifest.yml` run 51676323839 2026-12-24T22:13:10Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `deploy-fte-events-json.yml` run 51676325357 2026-12-24T22:13:11Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `weekly-filter.yml` run 51676326671 2026-12-24T22:13:12Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `ueps_smoke_tests.yml` run 51676328283 2026-12-24T22:13:12Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `feature-stability-check.yml` run 51676329774 2026-12-24T22:13:13Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `ai-leaderboard-freshness.yml` run 51676331315 2026-12-24T22:13:13Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `decile-separation-test.yml` run 51676332905 2026-12-24T22:13:14Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `proven-strategies-scanner.yml` run 51676334396 2026-12-24T22:13:15Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `torontoevent-rapid-validation.yml` run 51676335836 2026-12-24T22:13:15Z branch=fix/worktree-rm-guard - class WS_CLASS
- `weekly-strategy-scorecard.yml` run 51676337250 2026-12-24T22:13:16Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `alpha-trend-catcher.yml` run 51676338714 2026-12-24T22:13:17Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `branch-large-file-dup-guard.yml` run 51676340168 2026-12-24T22:13:17Z branch=fix/worktree-rm-guard - class DEFECT
- `contested-pick-checker.yml` run 51676341757 2026-12-24T22:13:18Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `conviction-picks.yml` run 51676343231 2026-12-24T22:13:18Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `enhanced-ml-crypto.yml` run 51676344662 2026-12-24T22:13:19Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `research-orchestrator.yml` run 51676345989 2026-12-24T22:13:20Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `feature-signals-hourly.yml` run 51676347495 2026-12-24T22:13:20Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `alpha-equity-breakout.yml` run 51676349106 2026-12-24T22:13:21Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `ml-battleground-f.yml` run 51676350684 2026-12-24T22:13:21Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `stocksunify2-pull.yml` run 51676352199 2026-12-24T22:13:22Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `academic-strategies-daily.yml` run 51676354997 2026-12-24T22:13:23Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `stocksunify2-ledger-port.yml` run 51676353772 2026-12-24T22:13:23Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `gha-stale-workflows-audit.yml` run 51676356477 2026-12-24T22:13:24Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `auto-shutdown-monitor.yml` run 51676357842 2026-12-24T22:13:24Z branch=fix/worktree-rm-guard - class GUARD_OK
- `value_resolver_quarterly.yml` run 51676359316 2026-12-24T22:13:25Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `deploy-alpha-dashboard.yml` run 51676362063 2026-12-24T22:13:26Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `claudes-test-portfolios.yml` run 51676360673 2026-12-24T22:13:26Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `edge-stability-refresh.yml` run 51676363412 2026-12-24T22:13:27Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `bond-agent.yml` run 51676364818 2026-12-24T22:13:27Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `no-stale-db-passwords.yml` run 51676366322 2026-12-24T22:13:28Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `pod-emission-audit.yml` run 51676369183 2026-12-24T22:13:29Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `now-scanner.yml` run 51676367819 2026-12-24T22:13:29Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `runner-smoke-test.yml` run 51676370774 2026-12-24T22:13:30Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `ci-tests.yml` run 51676372156 2026-12-24T22:13:31Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `commodities-agent.yml` run 51676373467 2026-12-24T22:13:31Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `cross-aggregator.yml` run 51676374921 2026-12-24T22:13:32Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `deploy-findcryptopairs-ftp.yml` run 51676376288 2026-12-24T22:13:32Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `picks-now-refresh.yml` run 51676377803 2026-12-24T22:13:33Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `simulation-picks-resolver.yml` run 51676379179 2026-12-24T22:13:34Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `system-health-check.yml` run 51676380609 2026-12-24T22:13:34Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `copytrader-tracker.yml` run 51676382064 2026-12-24T22:13:35Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `self_optimizing_trading.yml` run 51676383486 2026-12-24T22:13:35Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `forward_test.yml` run 51676384954 2026-12-24T22:13:36Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `auto-retire-daily.yml` run 51676387607 2026-12-24T22:13:37Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `gha-summary-report.yml` run 51676386213 2026-12-24T22:13:37Z branch=fix/worktree-rm-guard - class FIXED_PR
- `deploy-battleground-ftp.yml` run 51676390460 2026-12-24T22:13:38Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `crypto-test-portfolios.yml` run 51676389091 2026-12-24T22:13:38Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `deploy-fte-index.yml` run 51676391836 2026-12-24T22:13:39Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `pick-data-quality-gate.yml` run 51676393357 2026-12-24T22:13:40Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `rsi5070-forward-snapshot.yml` run 51676394694 2026-12-24T22:13:40Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `claude-gainer-ml-live.yml` run 51676396019 2026-12-24T22:13:41Z branch=fix/worktree-rm-guard - class RESTORED
- `momentum-catcher.yml` run 51676397407 2026-12-24T22:13:41Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `provenance-verify.yml` run 51676398867 2026-12-24T22:13:42Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `fetch-movies-v3.yml` run 51676401805 2026-12-24T22:13:43Z branch=fix/worktree-rm-guard - class WS_CLASS
- `signal-integrator.yml` run 51676400330 2026-12-24T22:13:43Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `audit-dashboard.yml` run 51676404662 2026-12-24T22:13:44Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `forward-benchmark-ledger.yml` run 51676403305 2026-12-24T22:13:44Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `sign-coherence-gate.yml` run 51676406133 2026-12-24T22:13:45Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `swing_screener_daily.yml` run 51676408712 2026-12-24T22:13:46Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `signal_tracking.yml` run 51676407394 2026-12-24T22:13:46Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `swarm-sync-v2.yml` run 51676410109 2026-12-24T22:13:47Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `validation-gates.yml` run 51676411224 2026-12-24T22:13:47Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `automated-reporting.yml` run 51676412443 2026-12-24T22:13:48Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `live_trading.yml` run 51676413676 2026-12-24T22:13:49Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `data-pipeline-test.yml` run 51676415039 2026-12-24T22:13:49Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `benchmark-comparison.yml` run 51676417872 2026-12-24T22:13:50Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `verified-pilot-daily.yml` run 51676416427 2026-12-24T22:13:50Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `db-backup-email.yml` run 51676419192 2026-12-24T22:13:51Z branch=fix/worktree-rm-guard - class NEEDS_SECRET
- `goldmine-tracker.yml` run 51676420462 2026-12-24T22:13:51Z branch=fix/worktree-rm-guard - class EXTERNAL
- `momentum-scanner.yml` run 51676421878 2026-12-24T22:13:52Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `pod-h201-forward-clock.yml` run 51676424459 2026-12-24T22:13:53Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `mutation-analysis-report.yml` run 51676423217 2026-12-24T22:13:53Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `specialized-scanners.yml` run 51676425826 2026-12-24T22:13:54Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `h004-backtest.yml` run 51676427314 2026-12-24T22:13:54Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `blacklist-reconciler.yml` run 51676428792 2026-12-24T22:13:55Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `money-ready-snapshot.yml` run 51676430335 2026-12-24T22:13:56Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `scrape-events.yml` run 51676431767 2026-12-24T22:13:56Z branch=fix/worktree-rm-guard - class FIXED
- `swarm-pick-review.yml` run 51676434344 2026-12-24T22:13:57Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `signal-recorder.yml` run 51676433031 2026-12-24T22:13:57Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `gha-workflow-census.yml` run 51676435697 2026-12-24T22:13:58Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `prereg-denominator-guard.yml` run 51676437622 2026-12-24T22:13:59Z branch=fix/worktree-rm-guard - class NEEDS_LOG
- `deploy-findcryptopairs-ftp.yml` run 51676439505 2026-12-24T22:14:00Z branch=main - class NEEDS_LOG

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
