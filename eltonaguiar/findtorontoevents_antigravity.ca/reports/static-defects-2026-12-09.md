# Static defect scan - 2026-12-09

444 workflows scanned, **312 flagged**. Scheduled workflows listed first.
No API calls: this is a static read of the corpus YAML + `INDEX.json`.

## Counts by defect

| Code | Count | Draft fix |
|---|---|---|
| PIP_NO_CACHE | 214 | Add `cache: 'pip'` to setup-python or actions/cache on ~/.cache/pip with a stable key. |
| CANCEL_CASCADE | 99 | Use a fixed group name (or cancel only on PR). cancel-in-progress:true + per-ref group cancels the previous run 6s in. |
| CONTINUE_ON_ERROR | 78 | Annotate with ::warning or a `# silent-ok:` comment; the silent-step ratchet counts it. |
| PUSH_TRIGGER_WRITER | 22 | Remove the push trigger (cron picks up changes) or add paths filters; push+commit is a cascade. |
| RESIDUE_FILE | 21 | Disabled/draft/retired file: keep as documentation, or delete the file and the Actions row. |
| HIGH_FAIL | 16 | Fix failures before optimizing runtime; each failed run wastes the full average. |
| SCHEDULED_RED | 6 | Read the failed log, fix the cause, validate with a fresh run. |
| WRITER_NO_CONCURRENCY | 6 | Add a named concurrency group with cancel-in-progress:false so pushes serialize. |
| VERY_LONG_RUN | 4 | Split the job, cache dependencies, or cap with timeout-minutes; review per the long-run report. |
| NO_TIMEOUT | 3 | Add job-level timeout-minutes; a hung job holds a runner indefinitely. |
| SCHEDULED_SKIPPED | 1 | A skipped schedule is not a pass. Check `if:` guards and upstream conditions. |

## Scheduled workflows (priority)

| Workflow | Q | Runs | Avg min | Fail% | Flags |
|---|---|---|---|---|---|
| `meme-scanner-v2` | Q2 | 1174 | 1.0 | 0.0 | PIP_NO_CACHE, CONTINUE_ON_ERROR |
| `tv-paper-tpsl-watchdog` | Q2 | 700 | 1.0 | 0.0 | CANCEL_CASCADE, CONTINUE_ON_ERROR |
| `secret-scan` | Q2 | 677 | 2.4 | 0.38 | CANCEL_CASCADE |
| `torontoevent-deploy-riseoftheclaw` | Q2 | 641 | 4.4 | 0.0 | CANCEL_CASCADE, PIP_NO_CACHE, CONTINUE_ON_ERROR |
| `deploy-findcryptopairs-ftp` | Q2 | 403 | 1.1 | 0.0 | CANCEL_CASCADE, CONTINUE_ON_ERROR |
| `multi-asset-scanner` | Q2 | 395 | 2.6 | 0.0 | PIP_NO_CACHE, CONTINUE_ON_ERROR |
| `deploy-riseoftheclaw` | Q2 | 393 | 4.3 | 1.08 | PIP_NO_CACHE |
| `regime-terminal` | Q2 | 389 | 3.2 | 9.38 | PIP_NO_CACHE |
| `signal-engine` | Q2 | 388 | 3.5 | 0.0 | PIP_NO_CACHE |
| `claudes-test-portfolios` | Q2 | 386 | 2.3 | 0.0 | PUSH_TRIGGER_WRITER, CONTINUE_ON_ERROR |
| `quan-engine-live` | Q2 | 384 | 3.1 | 8.0 | CONTINUE_ON_ERROR |
| `alpha-quant-stack` | Q2 | 379 | 1.1 | 0.0 | PIP_NO_CACHE |
| `cross-aggregator` | Q2 | 379 | 3.5 | 0.0 | PIP_NO_CACHE, CONTINUE_ON_ERROR |
| `momentum-catcher` | Q2 | 379 | 1.6 | 0.0 | PIP_NO_CACHE |
| `torontoevent-spike-scanner` | Q2 | 379 | 1.1 | 0.0 | CANCEL_CASCADE |
| `winner-pattern-scanner` | Q2 | 379 | 2.1 | 0.0 | PIP_NO_CACHE |
| `actions-failure-guardian` | Q2 | 378 | 3.1 | 0.0 | PIP_NO_CACHE |
| `crypto-intraday-sim` | Q2 | 377 | 2.5 | 3.26 | PIP_NO_CACHE |
| `gainer-predictor` | Q2 | 374 | 14.1 | 0.0 | PIP_NO_CACHE |
| `guard-bare-git-add` | Q2 | 253 | 1.0 | 0.88 | CANCEL_CASCADE, PUSH_TRIGGER_WRITER |
| `copy-trader-intelligence` | Q2 | 252 | 26.8 | 2.13 | PIP_NO_CACHE, CONTINUE_ON_ERROR |
| `db-freshness-guardian` | Q1 | 250 | 1.3 | 11.32 | HIGH_FAIL, CONTINUE_ON_ERROR |
| `master-automation-scheduler` | Q2 | 249 | 1.1 | 3.17 | CANCEL_CASCADE, PIP_NO_CACHE |
| `analyst-tracker` | Q2 | 241 | 2.2 | 0.0 | CONTINUE_ON_ERROR |
| `provenance-verify` | Q2 | 235 | 1.2 | 0.0 | PUSH_TRIGGER_WRITER, PIP_NO_CACHE |
| `deploy-battleground-ftp` | Q2 | 228 | 1.2 | 0.0 | CANCEL_CASCADE, CONTINUE_ON_ERROR |
| `qa-market-validation` | Q1 | 222 | 9.8 | 11.11 | HIGH_FAIL, PUSH_TRIGGER_WRITER |
| `audit-drift-telemetry` | Q2 | 215 | 1.0 | 0.0 | CANCEL_CASCADE |
| `torontoevent-backtest-and-deploy` | Q2 | 207 | 3.9 | 0.0 | PUSH_TRIGGER_WRITER, PIP_NO_CACHE |
| `baby-strat-forward-paper` | Q2 | 199 | 20.1 | 0.0 | PUSH_TRIGGER_WRITER, PIP_NO_CACHE, CONTINUE_ON_ERROR |
| `live_tracker` | Q2 | 199 | 1.8 | 0.0 | PUSH_TRIGGER_WRITER, PIP_NO_CACHE |
| `coinglass-scanner` | Q2 | 197 | 3.4 | 2.08 | PIP_NO_CACHE, CONTINUE_ON_ERROR |
| `forward-tracking-v2` | Q2 | 194 | 2.5 | 0.0 | PIP_NO_CACHE |
| `obi-snapshot` | Q2 | 194 | 1.4 | 0.0 | PIP_NO_CACHE |
| `torontoevent-rapid-validation` | Q2 | 194 | 1.0 | 0.0 | CANCEL_CASCADE, CONTINUE_ON_ERROR |
| `copy-trader-forward-test` | Q2 | 193 | 7.2 | 0.0 | PIP_NO_CACHE |
| `luxalgo-signals` | Q2 | 193 | 2.1 | 0.0 | PIP_NO_CACHE |
| `audit-hourly-update` | Q2 | 192 | 1.0 | 0.0 | PIP_NO_CACHE |
| `conviction-picks` | Q2 | 192 | 1.1 | 0.0 | PIP_NO_CACHE |
| `darwin-evolution` | Q2 | 192 | 9.4 | 0.0 | PIP_NO_CACHE |
| `dashboard-pick-trader` | Q2 | 192 | 1.2 | 0.0 | PIP_NO_CACHE |
| `feed-health` | Q2 | 192 | 1.0 | 0.0 | CANCEL_CASCADE, PIP_NO_CACHE |
| `hourly-master-picks` | Q2 | 192 | 1.1 | 0.0 | PIP_NO_CACHE |
| `hub-sync` | Q2 | 192 | 1.0 | 0.0 | PIP_NO_CACHE |
| `live-monitor-refresh` | Q2 | 192 | 1.3 | 0.0 | CANCEL_CASCADE, CONTINUE_ON_ERROR |
| `mega-mutation-tracker` | Q2 | 192 | 1.6 | 0.0 | CONTINUE_ON_ERROR |
| `ml-battleground-f` | Q2 | 192 | 1.2 | 0.0 | PIP_NO_CACHE |
| `prediction-quality-tracker` | Q2 | 192 | 1.1 | 0.0 | PIP_NO_CACHE |
| `send-accountability-reminders` | Q2 | 192 | 1.0 | 0.0 | CANCEL_CASCADE |
| `signal-integrator` | Q2 | 192 | 2.3 | 0.0 | PIP_NO_CACHE |
| `signal-quality-monitor` | Q2 | 192 | 2.0 | 0.0 | PIP_NO_CACHE |
| `strategy-funnel-hourly` | Q2 | 192 | 2.4 | 0.0 | PIP_NO_CACHE |
| `breakout-arena` | Q2 | 191 | 1.6 | 0.0 | PIP_NO_CACHE |
| `discord_status` | Q2 | 191 | 1.0 | 0.0 | CANCEL_CASCADE, PIP_NO_CACHE |
| `ghcopilot-paper-monitor` | Q2 | 191 | 1.2 | 0.0 | PIP_NO_CACHE |
| `mercury2-scan` | Q2 | 191 | 3.0 | 0.0 | PIP_NO_CACHE |
| `missed-opportunity-scan` | Q2 | 191 | 1.1 | 0.0 | PIP_NO_CACHE |
| `picks-now-live-pnl` | Q2 | 191 | 4.1 | 0.0 | PIP_NO_CACHE, CONTINUE_ON_ERROR |
| `portfolio-tracker` | Q2 | 191 | 1.3 | 0.0 | PIP_NO_CACHE |
| `quick-guess-ml` | Q2 | 191 | 2.3 | 0.0 | PIP_NO_CACHE |
| `hindsight-learner` | Q2 | 190 | 4.0 | 0.0 | PIP_NO_CACHE |
| `asterdex-paper-trading` | Q2 | 184 | 1.2 | 0.0 | PIP_NO_CACHE |
| `meme-scanner` | Q2 | 160 | 1.1 | 0.0 | CONTINUE_ON_ERROR |
| `strategy-hub-db-publish` | Q2 | 119 | 2.0 | 0.0 | PIP_NO_CACHE, CONTINUE_ON_ERROR |
| `alpha-engine-live` | Q2 | 106 | 53.0 | 0.0 | CONTINUE_ON_ERROR |
| `backfill` | Q1 | 106 | 3.9 | 15.62 | SCHEDULED_RED, HIGH_FAIL |
| `signal_tracking` | Q2 | 104 | 3.6 | 0.0 | PUSH_TRIGGER_WRITER |
| `market_beating` | Q2 | 100 | 3.1 | 0.0 | PUSH_TRIGGER_WRITER |
| `gha-failure-digest` | Q4 | 99 | 1.3 | 0.0 | CONTINUE_ON_ERROR |
| `forward-signal-scanner` | Q4 | 98 | 6.3 | 0.0 | PIP_NO_CACHE |
| `copytrader-tracker` | Q4 | 97 | 1.4 | 0.0 | PIP_NO_CACHE |
| `dynamic-universe` | Q4 | 97 | 1.2 | 0.0 | PIP_NO_CACHE |
| `fc-crypto-pro` | Q4 | 97 | 1.0 | 0.0 | PIP_NO_CACHE |
| `live_spike_trading` | Q4 | 97 | 15.0 | 0.0 | PIP_NO_CACHE, CONTINUE_ON_ERROR |
| `pick-monitor-30min` | Q4 | 97 | 1.3 | 0.0 | PIP_NO_CACHE |
| `social-prediction-tracker` | Q4 | 97 | 7.2 | 0.0 | CONTINUE_ON_ERROR |
| `strategy-forward-tester` | Q4 | 97 | 1.6 | 0.0 | PIP_NO_CACHE |
| `system-health-check` | Q4 | 97 | 1.2 | 0.0 | PIP_NO_CACHE |
| `check-streamer-status` | Q4 | 96 | 3.3 | 0.0 | CANCEL_CASCADE |
| `daily-feed-summary` | Q4 | 96 | 1.0 | 0.0 | PIP_NO_CACHE |
| `proven-strategies-scanner` | Q4 | 96 | 4.4 | 0.0 | PIP_NO_CACHE |
| `spike-scanner` | Q4 | 96 | 1.0 | 0.0 | CANCEL_CASCADE |
| `update-creator-news` | Q4 | 96 | 4.7 | 0.0 | CANCEL_CASCADE |
| `top-gainers-scan` | Q4 | 84 | 1.1 | 0.0 | PIP_NO_CACHE |
| `audit-dashboard` | Q3 | 76 | 74.3 | 27.27 | VERY_LONG_RUN, HIGH_FAIL, CONTINUE_ON_ERROR |
| `genome-daily-pipeline` | Q3 | 75 | 26.0 | 13.04 | HIGH_FAIL, PUSH_TRIGGER_WRITER, CONTINUE_ON_ERROR |
| `audit-frontend-manifest` | Q4 | 60 | 1.2 | 0.0 | PUSH_TRIGGER_WRITER |
| `self_optimizing_trading` | Q3 | 58 | 3.0 | 28.57 | HIGH_FAIL, PUSH_TRIGGER_WRITER |
| `dna_strategy_pipeline` | Q4 | 56 | 10.4 | 0.0 | PUSH_TRIGGER_WRITER |
| `backtest-and-deploy` | Q4 | 54 | 4.4 | 0.0 | PUSH_TRIGGER_WRITER, PIP_NO_CACHE |
| `autonomous_trading` | Q4 | 53 | 3.1 | 0.0 | PUSH_TRIGGER_WRITER |
| `gha-queue-audit` | Q4 | 53 | 12.2 | 0.0 | PIP_NO_CACHE |
| `gha-health-audit` | Q3 | 52 | 3.1 | 20.0 | HIGH_FAIL |
| `gha-quality-framework` | Q3 | 52 | 1.1 | 68.75 | HIGH_FAIL, PIP_NO_CACHE |
| `master-picks-health` | Q4 | 51 | 1.0 | 0.0 | CANCEL_CASCADE, PIP_NO_CACHE |
| `rapid-validation-claudecode_feb152026` | Q4 | 50 | 1.1 | 0.0 | CANCEL_CASCADE, CONTINUE_ON_ERROR |
| `deploy-vetted-picks` | Q4 | 49 | 3.6 | 0.0 | PIP_NO_CACHE |
| `forward_test` | Q4 | 49 | 1.9 | 0.0 | PIP_NO_CACHE |
| `momentum-scanner` | Q4 | 49 | 1.5 | 0.0 | PIP_NO_CACHE |
| `parquet-ingest` | Q4 | 49 | 1.9 | 0.0 | PIP_NO_CACHE |
| `specialized-scanners` | Q4 | 49 | 3.8 | 0.0 | PIP_NO_CACHE |
| `ueps-pick-runner` | Q4 | 49 | 13.0 | 0.0 | PIP_NO_CACHE, CONTINUE_ON_ERROR |
| `discord-heartbeat` | Q4 | 48 | 1.0 | 0.0 | CANCEL_CASCADE, PIP_NO_CACHE |
| `forward-observations-ingest` | Q4 | 48 | 1.1 | 0.0 | PIP_NO_CACHE, CONTINUE_ON_ERROR |
| `picks_dispatch` | Q4 | 48 | 1.2 | 0.0 | CANCEL_CASCADE, PIP_NO_CACHE |
| `strategy-health-monitor` | Q4 | 48 | 2.6 | 0.0 | PIP_NO_CACHE |
| `gha-summary-report` | Q3 | 39 | 7.7 | 36.36 | HIGH_FAIL |
| `kalshi-snapshot` | Q4 | 37 | 2.2 | 0.0 | PIP_NO_CACHE |
| `fx-cost-overlap` | Q4 | 36 | 3.8 | 0.0 | PIP_NO_CACHE |
| `clean-ledger-v2-rebuild` | Q4 | 34 | 3.0 | 0.0 | PIP_NO_CACHE |
| `crypto-winner-scan` | Q4 | 33 | 1.0 | 0.0 | CANCEL_CASCADE, CONTINUE_ON_ERROR |
| `discord-bot` | Q4 | 33 | 343.6 | 0.0 | VERY_LONG_RUN |
| `audit3-ledger` | Q4 | 32 | 4.0 | 0.0 | PIP_NO_CACHE, CONTINUE_ON_ERROR |
| `buy-now-analysis` | Q4 | 32 | 1.0 | 0.0 | PIP_NO_CACHE |
| `data-pipeline-test` | Q4 | 32 | 5.1 | 0.0 | PIP_NO_CACHE, CONTINUE_ON_ERROR |
| `hoffman-tracker` | Q4 | 32 | 1.1 | 0.0 | CANCEL_CASCADE, PIP_NO_CACHE |
| `ml-feedback-loop` | Q4 | 32 | 1.2 | 0.0 | PIP_NO_CACHE |
| `ml-health-monitor` | Q4 | 32 | 1.2 | 0.0 | CANCEL_CASCADE, PIP_NO_CACHE |
| `ml-model-autotraining` | Q4 | 32 | 4.9 | 0.0 | CONTINUE_ON_ERROR |
| `refresh-top-movies` | Q4 | 32 | 1.1 | 0.0 | CONTINUE_ON_ERROR |
| `anti-overfit-gate` | Q4 | 31 | 1.9 | 0.0 | PIP_NO_CACHE, CONTINUE_ON_ERROR |
| `fetch-movies-v3` | Q4 | 27 | 1.1 | 0.0 | CONTINUE_ON_ERROR |
| `forex-agent` | Q4 | 24 | 2.2 | 0.0 | PIP_NO_CACHE |
| `forex-smart-picks` | Q4 | 24 | 2.0 | 0.0 | PIP_NO_CACHE |
| `goldmine-tracker` | Q4 | 24 | 1.0 | 0.0 | CANCEL_CASCADE |
| `picks-now-refresh` | Q4 | 24 | 15.2 | 0.0 | CANCEL_CASCADE, PIP_NO_CACHE, CONTINUE_ON_ERROR |
| `torontoevent-goldmine-tracker` | Q4 | 24 | 1.0 | 0.0 | CANCEL_CASCADE |
| `traditional-test-portfolios` | Q4 | 24 | 2.4 | 0.0 | PIP_NO_CACHE |
| `non-crypto-ab-test` | Q4 | 23 | 2.0 | 0.0 | PIP_NO_CACHE |
| `backtest-trades-import` | Q4 | 22 | 1.8 | 0.0 | PIP_NO_CACHE |
| `gha-skipped-run-gate` | Q4 | 22 | 2.9 | 9.09 | SCHEDULED_RED, PIP_NO_CACHE |
| `strategy-exploration` | Q4 | 20 | 37.6 | 0.0 | PIP_NO_CACHE |
| `db-sync-to-mirror` | Q4 | 19 | 2.6 | 0.0 | CANCEL_CASCADE |
| `forward-benchmark-ledger` | Q4 | 18 | 3.1 | 0.0 | PIP_NO_CACHE |
| `pre-spike-scan` | Q4 | 18 | 1.7 | 0.0 | PIP_NO_CACHE |
| `audit3-health` | Q4 | 16 | 1.0 | 0.0 | CONTINUE_ON_ERROR |
| `honest-kill-switch` | Q4 | 16 | 1.1 | 0.0 | PIP_NO_CACHE |
| `scrape-events` | Q4 | 16 | 3.5 | 0.0 | PIP_NO_CACHE |
| `forward-ledger-sync` | Q4 | 14 | 2.0 | 0.0 | PIP_NO_CACHE |
| `commodities-agent` | Q4 | 13 | 2.3 | 0.0 | PIP_NO_CACHE, CONTINUE_ON_ERROR |
| `etf-trend-forward-month-end` | Q4 | 13 | 7.0 | 0.0 | PIP_NO_CACHE |
| `futures-agent` | Q4 | 13 | 1.2 | 0.0 | PIP_NO_CACHE |
| `pod-emission-audit` | Q4 | 13 | 1.0 | 0.0 | PIP_NO_CACHE |
| `equities-agent` | Q4 | 12 | 1.3 | 0.0 | PIP_NO_CACHE |
| `full-site-js-errors` | Q3 | 12 | 6.2 | 16.67 | HIGH_FAIL, CANCEL_CASCADE |
| `gate-config-emit` | Q4 | 12 | 1.0 | 0.0 | PUSH_TRIGGER_WRITER |
| `gha-workflow-audit` | Q4 | 12 | 4.9 | 0.0 | PIP_NO_CACHE |
| `automated-reporting` | Q4 | 11 | 2.7 | 0.0 | PIP_NO_CACHE |
| `money-ready-snapshot` | Q3 | 11 | 5.0 | 20.0 | HIGH_FAIL, PIP_NO_CACHE |
| `optimize-score-thresholds` | Q4 | 11 | 2.4 | 0.0 | CONTINUE_ON_ERROR |
| `pick-data-quality-gate` | Q4 | 11 | 1.0 | 0.0 | CANCEL_CASCADE, CONTINUE_ON_ERROR |
| `sign-coherence-gate` | Q4 | 11 | 1.8 | 0.0 | PIP_NO_CACHE |
| `validate-hf-asset-class` | Q4 | 11 | 1.0 | 0.0 | CANCEL_CASCADE, PIP_NO_CACHE |
| `worldclass-pipeline` | Q4 | 11 | 11.8 | 0.0 | CANCEL_CASCADE, CONTINUE_ON_ERROR |
| `ab_analysis` | Q4 | 10 | 2.0 | 0.0 | PUSH_TRIGGER_WRITER, PIP_NO_CACHE, CONTINUE_ON_ERROR |
| `cross-db-audit` | Q4 | 10 | 1.0 | 0.0 | CANCEL_CASCADE, PIP_NO_CACHE |
| `schema-drift-watchdog` | Q4 | 10 | 1.0 | 0.0 | CANCEL_CASCADE, PIP_NO_CACHE |
| `ai-leaderboard-freshness` | Q4 | 9 | 3.1 | 0.0 | PIP_NO_CACHE, CONTINUE_ON_ERROR |
| `index-creator-content` | Q4 | 9 | 5.4 | 0.0 | CANCEL_CASCADE |
| `model-picks-emission` | Q3 | 9 | 3.4 | 33.33 | HIGH_FAIL, PIP_NO_CACHE |
| `rsi5070-forward-snapshot` | Q4 | 9 | 3.4 | 0.0 | PIP_NO_CACHE, CONTINUE_ON_ERROR |
| `auto-shutdown-monitor` | Q4 | 8 | 1.0 | 0.0 | CANCEL_CASCADE, PIP_NO_CACHE |
| `daily-scrutiny-engine` | Q4 | 8 | 3.1 | 0.0 | CONTINUE_ON_ERROR |
| `daily_runs` | Q4 | 8 | 2.0 | 0.0 | CANCEL_CASCADE, PIP_NO_CACHE |
| `db-backup-email` | Q4 | 8 | 2.4 | 0.0 | CANCEL_CASCADE |
| `db-sync-bidirectional` | Q4 | 8 | 2.0 | 0.0 | CANCEL_CASCADE |
| `eq-forward-tracker` | Q3 | 8 | 4.6 | 42.86 | HIGH_FAIL, PIP_NO_CACHE |
| `gha-stale-workflows-audit` | Q4 | 8 | 3.5 | 0.0 | CANCEL_CASCADE |
| `hierarchical-bayes` | Q4 | 8 | 1.9 | 0.0 | CANCEL_CASCADE, PIP_NO_CACHE |
| `hyro-bridge-regen` | Q4 | 8 | 1.4 | 0.0 | PIP_NO_CACHE |
| `hyro-daily` | Q4 | 8 | 4.1 | 0.0 | CONTINUE_ON_ERROR |
| `incidents-enhancements-nightly` | Q4 | 8 | 1.9 | 0.0 | PUSH_TRIGGER_WRITER |
| `incubator-pipeline` | Q4 | 8 | 5.9 | 0.0 | PIP_NO_CACHE |
| `ml-battleground-retrain` | Q4 | 8 | 2.0 | 0.0 | SCHEDULED_RED, PIP_NO_CACHE |
| `ml-gatekeeper-train-ab` | Q4 | 8 | 5.6 | 0.0 | PIP_NO_CACHE |
| `paper-pilot-daily` | Q4 | 8 | 1.0 | 0.0 | PIP_NO_CACHE |
| `pick-funnel-nightly` | Q4 | 8 | 2.0 | 0.0 | PIP_NO_CACHE, CONTINUE_ON_ERROR |
| `quant-auditor-deep-nightly` | Q4 | 8 | 1.0 | 0.0 | PIP_NO_CACHE |
| `refresh-creator-updates` | Q4 | 8 | 15.6 | 0.0 | CANCEL_CASCADE |
| `schema-drift-audit` | Q4 | 8 | 1.0 | 0.0 | CANCEL_CASCADE, PIP_NO_CACHE |
| `sleeve-daily` | Q4 | 8 | 1.0 | 0.0 | PIP_NO_CACHE |
| `smart-money-tracker` | Q4 | 8 | 3.5 | 0.0 | CANCEL_CASCADE, PIP_NO_CACHE, CONTINUE_ON_ERROR |
| `social_investigation` | Q4 | 8 | 1.0 | 0.0 | PIP_NO_CACHE |
| `spy-data-refresh` | Q4 | 8 | 1.1 | 0.0 | PIP_NO_CACHE |
| `statistical_validation` | Q4 | 8 | 2.8 | 0.0 | PIP_NO_CACHE |
| `stock-picks-writer` | Q4 | 8 | 1.0 | 0.0 | PIP_NO_CACHE |
| `strategy-health-report` | Q4 | 8 | 1.0 | 0.0 | CANCEL_CASCADE, PIP_NO_CACHE |
| `strategy-perf-by-class-rebuild` | Q4 | 8 | 1.6 | 0.0 | PIP_NO_CACHE |
| `swarm-pick-review` | Q4 | 8 | 2.6 | 0.0 | PIP_NO_CACHE, CONTINUE_ON_ERROR |
| `worldclass-intelligence` | Q4 | 8 | 4.9 | 0.0 | CANCEL_CASCADE, CONTINUE_ON_ERROR |
| `ai-tournament-price-tracker` | Q4 | 7 | 22.1 | 0.0 | PIP_NO_CACHE |
| `alpha-engine-daily-picks` | Q4 | 7 | 3.1 | 0.0 | CANCEL_CASCADE |
| `daily-picks-snapshot` | Q4 | 7 | 1.0 | 0.0 | CANCEL_CASCADE, CONTINUE_ON_ERROR |
| `etf-agent` | Q4 | 7 | 1.9 | 0.0 | PIP_NO_CACHE |
| `etf-forward-tracker` | Q3 | 7 | 1.1 | 33.33 | SCHEDULED_RED, HIGH_FAIL, PIP_NO_CACHE |
| `regime-detector` | Q4 | 7 | 1.1 | 0.0 | CANCEL_CASCADE, PIP_NO_CACHE |
| `sec-edgar-fetch` | Q4 | 7 | 1.0 | 0.0 | CANCEL_CASCADE, CONTINUE_ON_ERROR |
| `2hour_challenge` | Q4 | 6 | 122.2 | 0.0 | VERY_LONG_RUN, PIP_NO_CACHE |
| `ai-model-portfolios-daily` | Q4 | 6 | 5.0 | 0.0 | PIP_NO_CACHE, CONTINUE_ON_ERROR |
| `bond-agent` | Q4 | 6 | 1.3 | 0.0 | PIP_NO_CACHE |
| `daily-miracle-scan` | Q4 | 6 | 1.0 | 0.0 | CANCEL_CASCADE, CONTINUE_ON_ERROR |
| `daily-prices-yf-refresh` | Q4 | 6 | 2.2 | 0.0 | PIP_NO_CACHE |
| `edge-decay-check` | Q4 | 6 | 1.0 | 0.0 | CANCEL_CASCADE, PIP_NO_CACHE |
| `growth-stock-screener-daily` | Q4 | 6 | 3.3 | 0.0 | PIP_NO_CACHE, CONTINUE_ON_ERROR |
| `hc-parity` | Q3 | 6 | 1.0 | 60.0 | SCHEDULED_RED, HIGH_FAIL, PIP_NO_CACHE |
| `penny-skyrocket-runner` | Q4 | 6 | 1.8 | 0.0 | PIP_NO_CACHE |
| `penny-stock-picks` | Q4 | 6 | 7.2 | 0.0 | PIP_NO_CACHE |
| `swing_screener_daily` | Q4 | 6 | 3.0 | 0.0 | PIP_NO_CACHE, CONTINUE_ON_ERROR |
| `branch-large-file-dup-guard` | Q4 | 4 | 185.2 | 0.0 | VERY_LONG_RUN, SCHEDULED_RED |
| `full-suite-timing` | Q4 | 4 | 6.0 | 0.0 | PIP_NO_CACHE, CONTINUE_ON_ERROR |
| `deals-refresh` | Q4 | 2 | 1.0 | 0.0 | CANCEL_CASCADE, CONTINUE_ON_ERROR |
| `gha-job-census` | Q3 | 2 | 1.0 | 50.0 | HIGH_FAIL |
| `news-video-healthcheck` | Q4 | 2 | 1.0 | 0.0 | CANCEL_CASCADE |
| `algorithm-competition-refresh` | Q4 | 1 | 2.0 | 0.0 | PIP_NO_CACHE |
| `audit3-evidence` | Q4 | 1 | 1.0 | 0.0 | PIP_NO_CACHE |
| `beta-portfolio-refresh` | Q4 | 1 | 1.0 | 0.0 | PIP_NO_CACHE, CONTINUE_ON_ERROR |
| `bt-backtest-trades-sync` | Q4 | 1 | 7.0 | 0.0 | CANCEL_CASCADE, PIP_NO_CACHE, CONTINUE_ON_ERROR |
| `cftc-cot-refresh` | Q4 | 1 | 1.0 | 0.0 | CANCEL_CASCADE, PIP_NO_CACHE |
| `genome-evolution` | Q4 | 1 | 19.0 | 0.0 | PIP_NO_CACHE |
| `insider-trades-refresh` | Q4 | 1 | 6.0 | 0.0 | CANCEL_CASCADE, PIP_NO_CACHE |
| `mercury2-retrain` | Q4 | 1 | 16.0 | 0.0 | PIP_NO_CACHE |
| `ml-monthly-retrain` | Q4 | 1 | 43.0 | 0.0 | PIP_NO_CACHE |
| `monthly-tournament` | Q4 | 1 | 1.0 | 0.0 | PIP_NO_CACHE |
| `mutation-analysis-report` | Q4 | 1 | 1.0 | 0.0 | CANCEL_CASCADE |
| `overnight-mutations` | Q4 | 1 | 4.0 | 0.0 | PIP_NO_CACHE |
| `research-orchestrator` | Q4 | 1 | 2.0 | 0.0 | PIP_NO_CACHE |
| `riseoftheclaw-weekly-backtest` | Q4 | 1 | 2.0 | 0.0 | CANCEL_CASCADE, PIP_NO_CACHE |
| `secret-rotation-reminder` | Q4 | 1 | 1.0 | 0.0 | CANCEL_CASCADE |
| `simulation-picks-resolver` | Q4 | 1 | 1.0 | 0.0 | CANCEL_CASCADE, PIP_NO_CACHE |
| `stale-branch-cleanup` | Q4 | 1 | 9.0 | 0.0 | CANCEL_CASCADE |
| `strategy-tribunal` | Q4 | 1 | 1.0 | 0.0 | PIP_NO_CACHE |
| `taste-profile-scan` | Q4 | 1 | 17.0 | 0.0 | CANCEL_CASCADE, PIP_NO_CACHE |
| `torontoevent-algorithm-refresh` | Q4 | 1 | 2.0 | 0.0 | PIP_NO_CACHE |
| `value_screener_weekly` | Q4 | 1 | 13.0 | 0.0 | PIP_NO_CACHE, CONTINUE_ON_ERROR |
| `walk-forward-backtest` | Q4 | 1 | 7.0 | 0.0 | PIP_NO_CACHE |
| `weekly-filter` | Q4 | 1 | 1.0 | 0.0 | PIP_NO_CACHE, CONTINUE_ON_ERROR |
| `weekly-scorecard` | Q4 | 1 | 1.0 | 0.0 | PIP_NO_CACHE |
| `weekly-strategy-scorecard` | Q4 | 1 | 6.0 | 0.0 | PIP_NO_CACHE |
| `weekly_score_quartile_spread` | Q4 | 1 | 2.0 | 0.0 | CANCEL_CASCADE, PIP_NO_CACHE |
| `ai-tournament-pipeline` | Q? | None | None | None | SCHEDULED_SKIPPED, CONTINUE_ON_ERROR |
| `alpha-engine-bond` | Q? | None | None | None | RESIDUE_FILE |
| `alpha-suite-daily-refresh` | Q? | None | None | None | RESIDUE_FILE |
| `backup-verify` | Q4 | None | None | None | CANCEL_CASCADE |
| `battle_test` | Q? | None | None | None | CANCEL_CASCADE, PUSH_TRIGGER_WRITER, PIP_NO_CACHE |
| `bt-backtest-trades-sync-2` | Q? | None | None | None | PIP_NO_CACHE, CONTINUE_ON_ERROR, RESIDUE_FILE |
| `daily-stock-refresh` | Q? | None | None | None | CANCEL_CASCADE, CONTINUE_ON_ERROR, RESIDUE_FILE |
| `poc-picks-checkpoint` | Q? | None | None | None | PIP_NO_CACHE |
| `torontoevent-backtest-and-deploy-roocode` | Q? | None | None | None | WRITER_NO_CONCURRENCY, PUSH_TRIGGER_WRITER, PIP_NO_CACHE, NO_TIMEOUT, RESIDUE_FILE |
| `track-quick-picks` | Q? | None | None | None | CANCEL_CASCADE, RESIDUE_FILE |
| `value_resolver_quarterly` | Q? | None | None | None | PIP_NO_CACHE, CONTINUE_ON_ERROR |
| `weekly-stock-simulation` | Q? | None | None | None | CANCEL_CASCADE, CONTINUE_ON_ERROR, RESIDUE_FILE |

## Non-scheduled / other

| Workflow | Event | Runs | Flags |
|---|---|---|---|
| `no-stale-db-passwords` | pull_request | 1072 | CANCEL_CASCADE |
| `deploy-competition-to-site` | workflow_run | 1013 | CONTINUE_ON_ERROR |
| `ci` | push | 895 | CANCEL_CASCADE, PIP_NO_CACHE |
| `ci-tests` | pull_request | 849 | CANCEL_CASCADE, CONTINUE_ON_ERROR |
| `workflow-lint` | pull_request | 808 | CANCEL_CASCADE, PIP_NO_CACHE, CONTINUE_ON_ERROR |
| `protected-path-guard` | pull_request | 779 | PUSH_TRIGGER_WRITER |
| `conflict-marker-check` | pull_request | 733 | CANCEL_CASCADE |
| `tribunal-runtime-gate` | pull_request | 706 | CANCEL_CASCADE |
| `db-password-leak-guard` | pull_request | 590 | CANCEL_CASCADE |
| `panel-filename-guard` | pull_request | 512 | CANCEL_CASCADE, PIP_NO_CACHE |
| `verification-tests` | pull_request | 371 | CANCEL_CASCADE, PIP_NO_CACHE, CONTINUE_ON_ERROR |
| `masking-policy-lint` | pull_request | 341 | CANCEL_CASCADE, PIP_NO_CACHE |
| `f821-gate` | pull_request | 173 | CANCEL_CASCADE, PIP_NO_CACHE |
| `validation-gates` | pull_request | 81 | CANCEL_CASCADE, CONTINUE_ON_ERROR |
| `walkforward-gate` | pull_request | 76 | CANCEL_CASCADE, PIP_NO_CACHE, CONTINUE_ON_ERROR |
| `hypothesis-registry-guard` | pull_request | 44 | PIP_NO_CACHE |
| `money-ready-registry-gate` | pull_request | 24 | CANCEL_CASCADE, PIP_NO_CACHE |
| `quant-auditor-fast-pr` | pull_request | 22 | CANCEL_CASCADE, PIP_NO_CACHE |
| `php52-compat-lint` | pull_request | 15 | CANCEL_CASCADE, PIP_NO_CACHE |
| `bestiejob-page-qa` | pull_request | 12 | CANCEL_CASCADE |
| `php52-gate` | pull_request | 12 | PIP_NO_CACHE |
| `ueps_smoke_tests` | pull_request | 11 | CANCEL_CASCADE, PIP_NO_CACHE |
| `clear-channel-command` | workflow_dispatch | 6 | CANCEL_CASCADE, PIP_NO_CACHE |
| `wsl-runner-manager` | workflow_dispatch | 6 | CANCEL_CASCADE |
| `fix-battleground` | push | 4 | PUSH_TRIGGER_WRITER |
| `deploy-alpha-dashboard` | push | 1 | CONTINUE_ON_ERROR |
| `discord-token-selftest` | workflow_dispatch | 1 | CANCEL_CASCADE |
| `torontoevent-deploy-live-monitor` | push | 1 | CONTINUE_ON_ERROR |
| `ai-leaderboard-refresh-2` | workflow_dispatch | None | RESIDUE_FILE |
| `battleground-mass-backtest` | workflow_dispatch | None | PIP_NO_CACHE |
| `battleground-mass-backtest-part2` | workflow_dispatch | None | PIP_NO_CACHE |
| `battleground-mass-backtest-part2-2` | workflow_dispatch | None | PIP_NO_CACHE, RESIDUE_FILE |
| `closed-picks-command` | workflow_dispatch | None | CANCEL_CASCADE, PIP_NO_CACHE |
| `db-credentials-test` | workflow_dispatch | None | CANCEL_CASCADE, PIP_NO_CACHE |
| `deploy-pages` | push | None | NO_TIMEOUT, RESIDUE_FILE |
| `fast-stocks-competition` | workflow_dispatch | None | PIP_NO_CACHE |
| `fast-stocks-competition-2` | workflow_dispatch | None | PIP_NO_CACHE, RESIDUE_FILE |
| `fast-variants-master` | workflow_dispatch | None | PIP_NO_CACHE, RESIDUE_FILE |
| `fix-ghost-cards` | workflow_dispatch | None | CANCEL_CASCADE |
| `forward-test-daily` | workflow_dispatch | None | WRITER_NO_CONCURRENCY, PIP_NO_CACHE, RESIDUE_FILE |
| `gha-scan-job` | workflow_call | None | WRITER_NO_CONCURRENCY, PIP_NO_CACHE |
| `ml-battleground-a` | workflow_dispatch | None | PIP_NO_CACHE, RESIDUE_FILE |
| `ml-battleground-abc-pilots` | workflow_dispatch | None | WRITER_NO_CONCURRENCY, PIP_NO_CACHE, RESIDUE_FILE |
| `ml-battleground-b` | workflow_dispatch | None | PIP_NO_CACHE, RESIDUE_FILE |
| `ml-battleground-c` | workflow_dispatch | None | PIP_NO_CACHE, RESIDUE_FILE |
| `ml-gatekeeper-ab-bootstrap` | unknown | None | PIP_NO_CACHE, RESIDUE_FILE |
| `mysql-q001-sync` | unknown | None | WRITER_NO_CONCURRENCY, NO_TIMEOUT, RESIDUE_FILE |
| `mysql_dedup_fix` | workflow_dispatch | None | CANCEL_CASCADE, PIP_NO_CACHE |
| `paper-trading` | workflow_dispatch | None | WRITER_NO_CONCURRENCY, PIP_NO_CACHE, RESIDUE_FILE |
| `pick-flow-snapshot-fast` | workflow_dispatch | None | PIP_NO_CACHE |
| `pick-flow-snapshot-fast-2` | workflow_dispatch | None | PIP_NO_CACHE, RESIDUE_FILE |
| `pod-equity-breakout-emit` | workflow_dispatch | None | PIP_NO_CACHE |
| `prereg-denominator-guard` | pull_request | None | PIP_NO_CACHE |
| `real_2hour_challenge` | workflow_dispatch | None | PIP_NO_CACHE |
| `sports-betting-refresh` | workflow_dispatch | None | PIP_NO_CACHE, CONTINUE_ON_ERROR |
| `sports-data-snapshots` | workflow_dispatch | None | CONTINUE_ON_ERROR |
| `sports-forensics-weekly` | workflow_dispatch | None | CANCEL_CASCADE |
| `sports-smoke-and-e2e` | pull_request | None | CANCEL_CASCADE, PIP_NO_CACHE |
| `strategy-performance-no-regression` | pull_request | None | CANCEL_CASCADE |
| `test-fast` | workflow_dispatch | None | CANCEL_CASCADE |
| `workflow-pythonpath-guard` | pull_request | None | CANCEL_CASCADE, PIP_NO_CACHE |

## Shared cron expressions (queue pile-ups)

| Cron | Workflows | Slugs |
|---|---|---|
| `17 */4 * * *` | 2 | ci-tests, gha-queue-audit |
| `7,37 * * * *` | 2 | crypto-intraday-sim, ml-battleground-b |
| `0 14,18 * * 1-5` | 2 | fast-stocks-competition, fast-stocks-competition-2 |
| `2 */2 * * *` | 2 | ml-battleground-a, ml-strategy-reviver |
| `22,52 * * * *` | 2 | ml-battleground-abc-pilots, winner-pattern-scanner |
| `37 * * * *` | 2 | prediction-quality-tracker, sports-smoke-and-e2e |

Regenerate: `python tools/static_defect_scan.py`.
