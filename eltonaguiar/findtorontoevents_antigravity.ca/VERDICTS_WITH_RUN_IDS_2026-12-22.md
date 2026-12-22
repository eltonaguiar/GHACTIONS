# VERDICTS_WITH_RUN_IDS_2026-12-22.md

Every workflow named with its verdict **and the run id that proves it**, so a green verdict can
be checked later. My earlier REVIEW files named only non-green workflows; 7740 was right that a
green row without a run id is unauditable.

Method: `GET /actions/workflows/<file>/runs?per_page=1&branch=main`, newest run. Covers all 447
API entries (397 active + 50 disabled). Machine-readable twin:
`VERDICTS_WITH_RUN_IDS_2026-12-22.json`.

| verdict | count |
|---|---|
| SUCCESS | 379 |
| NONE | 20 |
| FAILURE | 18 |
| IN_PROGRESS | 17 |
| CANCELLED | 9 |
| SKIPPED | 2 |
| PENDING | 1 |
| QUEUED | 1 |
| **total** | **447** |

Rows carrying a real run id: **431** of 447.

## The 18 REDs

| workflow | run id | sha |
|---|---|---|
| `auto-shutdown-monitor.yml` | 50759094361 | 6ca64433 |
| `backtest-and-deploy.yml` | 50897358543 | 9693459f |
| `branch-large-file-dup-guard.yml` | 50591389955 | 0bdf547d |
| `db-backup-email.yml` | 50729403786 | d21498bd |
| `db-sync-to-mirror.yml` | 50748305919 | e0eb41d3 |
| `dna_strategy_pipeline.yml` | 50895444104 | 8c7e13f9 |
| `fetch-movies-v3.yml` | 50766971098 | 4947ae7c |
| `forex-smart-picks.yml` | 50819517690 | 1d4f9a55 |
| `genome-price-integrity-guard.yml` | 50737969527 | b3083534 |
| `goldmine-tracker.yml` | 50871033483 | 6ec395ad |
| `kimi-feb172026-live.yml` | 50915936431 | 151da557 |
| `mysql-stale-picks-resolver.yml` | 50728714231 | 3392ff84 |
| `ops-db-egress-probe-hosted.yml` | 50915591833 | 1f45bf97 |
| `quant-auditor-deep-nightly.yml` | 50746417940 | 714b4465 |
| `scrape-events.yml` | 50732438034 | d253034c |
| `torontoevent-deploy-riseoftheclaw.yml` | 50929269625 | e05d2c87 |
| `traditional-test-portfolios.yml` | 50884198148 | 3ebc31f8 |
| `weekly_score_quartile_spread.yml` | 50826909615 | 2419319f |

## Every GREEN, with its run id

Audit any of these: `gh run view <id> -R eltonaguiar/findtorontoevents_antigravity.ca`.

| workflow | run id | created | sha |
|---|---|---|---|
| `2hour_challenge.yml` | 50798905770 | 2026-12-21T12:18:07 | e059e797 |
| `ab_analysis.yml` | 50734778628 | 2026-12-21T05:22:57 | b1fbee6a |
| `academic-strategies-daily.yml` | 50809113342 | 2026-12-21T13:16:49 | 80cdca6b |
| `actions-failure-guardian.yml` | 50929157086 | 2026-12-21T23:50:53 | dd1892a9 |
| `adaptive-trust-tuner.yml` | 50799690050 | 2026-12-21T12:22:39 | f3d3826b |
| `ai-leaderboard-freshness.yml` | 50731124098 | 2026-12-21T04:52:42 | d1af059d |
| `ai-leaderboard-refresh.yml` | 45782798864 | 2026-11-26T08:23:49 | 9e14837b |
| `ai-model-portfolios-daily.yml` | 50919838272 | 2026-12-21T22:57:27 | fa42c2fb |
| `ai-tournament-price-tracker.yml` | 50927859333 | 2026-12-21T23:43:06 | 63f9113c |
| `algorithm-competition-refresh.yml` | 47639994223 | 2026-12-06T10:43:46 | fc904852 |
| `alpha-engine-daily-picks.yml` | 50912720054 | 2026-12-21T22:18:13 | c022cee3 |
| `alpha-engine-etf.yml` | 50869865090 | 2026-12-21T18:30:25 | 424d9d60 |
| `alpha-engine-fast.yml` | 50911663660 | 2026-12-21T22:12:35 | d89cb7d7 |
| `alpha-engine-live.yml` | 50914194741 | 2026-12-21T22:26:05 | 5d72973c |
| `alpha-equity-breakout.yml` | 50919408286 | 2026-12-21T22:55:00 | c7230f71 |
| `alpha-gainer-capture.yml` | 50927818770 | 2026-12-21T23:42:52 | a1d7abf6 |
| `alpha-quant-stack.yml` | 50743714013 | 2026-12-21T06:32:13 | f8450b53 |
| `alpha-verify-predictions.yml` | 50911768208 | 2026-12-21T22:13:10 | 099246b9 |
| `alpha-weekly-validation.yml` | 50744967201 | 2026-12-21T06:41:33 | ed5772c3 |
| `analyst-tracker.yml` | 50889619599 | 2026-12-21T20:16:15 | bf07a1e4 |
| `anti-overfit-gate.yml` | 50737501323 | 2026-12-21T05:44:18 | d642cab3 |
| `asset-class-freshness-watchdog.yml` | 50809652001 | 2026-12-21T13:19:46 | 5a4017a6 |
| `asterdex-paper-trading.yml` | 50923103556 | 2026-12-21T23:15:39 | 95e263e5 |
| `audit-dashboard.yml` | 50889508570 | 2026-12-21T20:15:41 | f3fb6108 |
| `audit-drift-telemetry.yml` | 50872725858 | 2026-12-21T18:45:36 | 2db7357c |
| `audit-frontend-manifest.yml` | 50752815463 | 2026-12-21T07:37:29 | 6b18e9e9 |
| `audit-hourly-update.yml` | 50924501006 | 2026-12-21T23:23:34 | 8eea987e |
| `audit-impact-tracker.yml` | 50866990142 | 2026-12-21T18:15:08 | a4b159f1 |
| `audit3-denylist-watchdog.yml` | 50928912455 | 2026-12-21T23:49:25 | 5669bfd0 |
| `audit3-evidence.yml` | 50737474248 | 2026-12-21T05:44:05 | d642cab3 |
| `audit3-health.yml` | 50898796295 | 2026-12-21T21:04:52 | d24c8a27 |
| `audit3-ledger.yml` | 50869715280 | 2026-12-21T18:29:38 | 424d9d60 |
| `audit4-page.yml` | 50525607091 | 2026-12-19T18:46:44 | b615aa1a |
| `auto-retire-daily.yml` | 50768123611 | 2026-12-21T09:16:55 | 75088f02 |
| `autonomous_trading.yml` | 50894972078 | 2026-12-21T20:44:40 | c277984e |
| `baby-strat-forward-paper.yml` | 50925385645 | 2026-12-21T23:28:42 | 5eaf1b02 |
| `backfill-features.yml` | 50729445611 | 2026-12-21T04:37:55 | d21498bd |
| `backfill.yml` | 50916258082 | 2026-12-21T22:37:18 | 8c584396 |
| `backtest-trades-import.yml` | 50733585724 | 2026-12-21T05:13:41 | 834bfcae |
| `backup-verify.yml` | 49483102061 | 2026-12-15T06:53:30 | f81fcf70 |
| `battleground-mass-backtest-part2.yml` | 45782869582 | 2026-11-26T08:24:19 | e2060505 |
| `battleground-mass-backtest.yml` | 45782875832 | 2026-11-26T08:24:21 | d0cc614a |
| `benchmark-comparison.yml` | 50751432048 | 2026-12-21T07:27:56 | d7df74d0 |
| `bestiejob-page-qa.yml` | 49588443623 | 2026-12-15T16:22:56 | 4f24585c |
| `beta-portfolio-refresh.yml` | 46591557410 | 2026-12-01T06:34:56 | 3162925b |
| `blacklist-reconciler.yml` | 50727998500 | 2026-12-21T04:25:46 | 178fe7ff |
| `bond-agent.yml` | 50817752691 | 2026-12-21T14:04:37 | c09a1755 |
| `breakout-arena.yml` | 50929562176 | 2026-12-21T23:53:23 | e05d2c87 |
| `bt-backtest-trades-sync.yml` | 50580756621 | 2026-12-20T04:26:30 | 1cb941c6 |
| `buy-now-analysis.yml` | 50931334565 | 2026-12-22T00:04:20 | ea3b21e8 |
| `cftc-cot-refresh.yml` | 50488110443 | 2026-12-19T12:35:48 | aa738219 |
| `check-streamer-status.yml` | 50919233416 | 2026-12-21T22:54:01 | de4bad92 |
| `ci-tests.yml` | 50890383483 | 2026-12-21T20:20:22 | 4af56b4e |
| `ci.yml` | 50934270553 | 2026-12-22T00:22:08 | c7bc0a1a |
| `claude-gainer-ml-live.yml` | 50913949693 | 2026-12-21T22:24:49 | 893b0899 |
| `claude-gainer-short-term.yml` | 50917539334 | 2026-12-21T22:44:30 | f0e33bf2 |
| `claudes-test-portfolios.yml` | 50929075647 | 2026-12-21T23:50:24 | dd1892a9 |
| `clean-ledger-v2-rebuild.yml` | 50933794847 | 2026-12-22T00:19:14 | 5ecde332 |
| `clear-channel-command.yml` | 48174926668 | 2026-12-08T22:18:26 | 34bd065f |
| `closed-picks-command.yml` | 45875901667 | 2026-11-26T18:26:12 | cbf73a45 |
| `coinglass-scanner.yml` | 50926420752 | 2026-12-21T23:34:38 | 2b5623d7 |
| `commodities-agent.yml` | 50892694510 | 2026-12-21T20:32:37 | a9e76ac6 |
| `conflict-marker-check.yml` | 50934270561 | 2026-12-22T00:22:08 | c7bc0a1a |
| `contested-pick-checker.yml` | 50925881377 | 2026-12-21T23:31:31 | 24b7c2eb |
| `continuous-improvement-monitor.yml` | 50911993928 | 2026-12-21T22:14:21 | c75c774b |
| `conviction-picks.yml` | 50929911357 | 2026-12-21T23:55:30 | 9e90330b |
| `copy-trader-forward-test.yml` | 50926758736 | 2026-12-21T23:36:31 | 07700db5 |
| `copytrader-tracker.yml` | 50917046755 | 2026-12-21T22:41:45 | 155c36c8 |
| `correlation-monitor.yml` | 50872359242 | 2026-12-21T18:43:42 | 209e167a |
| `cross-db-audit.yml` | 50743128560 | 2026-12-21T06:28:03 | c72ffd9e |
| `crypto-intraday-sim.yml` | 50927540038 | 2026-12-21T23:41:13 | 25c9d5df |
| `crypto-ml-edge.yml` | 26645634876 | 2026-05-29T15:18:10 | 3b4c102e |
| `crypto-ml-tracker.yml` | 50929710325 | 2026-12-21T23:54:17 | de20d558 |
| `crypto-ohlcv-refresh.yml` | 50897097233 | 2026-12-21T20:55:51 | 45aabad4 |
| `crypto-smart-picks.yml` | 50917282155 | 2026-12-21T22:43:03 | 326fd789 |
| `crypto-test-portfolios.yml` | 50892300264 | 2026-12-21T20:30:35 | 9ea9c562 |
| `crypto-winner-scan.yml` | 50935459429 | 2026-12-22T00:29:25 | e545580e |
| `daily-feed-summary.yml` | 50935071321 | 2026-12-22T00:27:01 | 7eb7d4a9 |
| `daily-miracle-scan.yml` | 50921079455 | 2026-12-21T23:04:32 | e79f369e |
| `daily-picks-snapshot.yml` | 50911400891 | 2026-12-21T22:11:11 | 142be7ed |
| `daily-prices-yf-refresh.yml` | 50761713036 | 2026-12-21T08:37:03 | 893f9e82 |
| `daily-scrutiny-engine.yml` | 50753371030 | 2026-12-21T07:41:28 | 65c86b05 |
| `daily-top-picks-filter.yml` | 50891180111 | 2026-12-21T20:24:38 | e6d05f48 |
| `daily_runs.yml` | 50702216372 | 2026-12-21T00:38:52 | 5c977044 |
| `darwin-evolution.yml` | 50929061071 | 2026-12-21T23:50:19 | dd1892a9 |
| `dashboard-pick-trader.yml` | 50927569072 | 2026-12-21T23:41:23 | 8ea354d4 |
| `data-pipeline-test.yml` | 50866902836 | 2026-12-21T18:14:42 | a4b159f1 |
| `db-credentials-test.yml` | 45758301886 | 2026-11-26T04:56:00 | 18a4ec98 |
| `db-freshness-guardian.yml` | 50935328975 | 2026-12-22T00:28:37 | 1e79734d |
| `db-sync-bidirectional.yml` | 50762579112 | 2026-12-21T08:42:39 | 350a1c29 |
| `deals-refresh.yml` | 50825024935 | 2026-12-21T14:42:06 | bdccd395 |
| `decile-separation-test.yml` | 50746918725 | 2026-12-21T06:55:48 | 2260d29f |
| `deploy-alpha-dashboard.yml` | 48552786656 | 2026-12-10T13:07:22 | fc9edf0c |
| `deploy-battleground-ftp.yml` | 50933494766 | 2026-12-22T00:17:23 | 323b6d95 |
| `deploy-bestiejob-page.yml` | 45782977682 | 2026-11-26T08:25:05 | ebba8cf1 |
| `deploy-competition-to-site.yml` | 50935096705 | 2026-12-22T00:27:10 | fa7e4f56 |
| `deploy-fc-api-env-godaddy.yml` | 45782984062 | 2026-11-26T08:25:07 | ebba8cf1 |
| `deploy-fc-api-hotfix.yml` | 49591965304 | 2026-12-15T16:39:01 | bfb7cfe3 |
| `deploy-fc-frontend.yml` | 48552786599 | 2026-12-10T13:07:22 | fc9edf0c |
| `deploy-findcryptopairs-ftp.yml` | 50927564626 | 2026-12-21T23:41:21 | 8ea354d4 |
| `deploy-friendtracker.yml` | 48551403427 | 2026-12-10T12:59:44 | 8b699c53 |
| `deploy-fte-events-json.yml` | 50780979886 | 2026-12-21T10:31:19 | 72195cbe |
| `deploy-fte-integrations.yml` | 48552787202 | 2026-12-10T13:07:22 | fc9edf0c |
| `deploy-health-watchdog.yml` | 50929300923 | 2026-12-21T23:51:46 | e05d2c87 |
| `deploy-movies-status-oracle.yml` | 46849456649 | 2026-12-02T09:17:11 | ed18e71c |
| `deploy-movieshows-all.yml` | 48200469198 | 2026-12-09T00:56:23 | 770c01cc |
| `deploy-movieshows2.yml` | 45780040964 | 2026-11-26T08:03:57 | 89689e96 |
| `deploy-movieshows3-hotfix.yml` | 45777640745 | 2026-11-26T07:45:03 | 55632b70 |
| `deploy-penny-backend.yml` | 48793506472 | 2026-12-11T13:35:22 | 020c8918 |
| `deploy-php-snapshot.yml` | 48416044579 | 2026-12-09T22:03:40 | ffc59b2e |
| `deploy-vetted-picks.yml` | 50895747662 | 2026-12-21T20:48:42 | 135c6de7 |
| `discord-heartbeat.yml` | 48197398222 | 2026-12-09T00:35:34 | 95d9d110 |
| `discord_status.yml` | 48199479468 | 2026-12-09T00:49:43 | 1a44b8b3 |
| `dispatch-registry-changed.yml` | 48157061140 | 2026-12-08T20:43:43 | 209f4a77 |
| `dna-mutation-cycle.yml` | 50734078547 | 2026-12-21T05:17:27 | 5b02abbd |
| `dxy-state-update.yml` | 50816214841 | 2026-12-21T13:56:15 | c9433a5d |
| `dynamic-alpha-engine.yml` | 50891713590 | 2026-12-21T20:27:24 | 404b705f |
| `dynamic-universe.yml` | 50912308461 | 2026-12-21T22:15:59 | e0d50f2d |
| `edge-decay-check.yml` | 50749557512 | 2026-12-21T07:14:52 | 19142216 |
| `edge-stability-daily.yml` | 50707578462 | 2026-12-21T01:27:15 | afa51758 |
| `edge-stability-refresh.yml` | 50703438669 | 2026-12-21T00:49:57 | 421e9d47 |
| `ema-retracement-scan.yml` | 50928587553 | 2026-12-21T23:47:24 | 9830fb6e |
| `enhanced-ml-crypto.yml` | 50916690125 | 2026-12-21T22:39:46 | 49605187 |
| `eq-forward-tracker.yml` | 50738084838 | 2026-12-21T05:48:57 | b3083534 |
| `equities-agent.yml` | 50901186718 | 2026-12-21T21:17:10 | ff146140 |
| `etf-agent.yml` | 50822053364 | 2026-12-21T14:26:37 | 30c2a47d |
| `etf-bond-scanner.yml` | 50823461934 | 2026-12-21T14:33:57 | a46efd09 |
| `etf-forward-tracker.yml` | 50737421937 | 2026-12-21T05:43:40 | d642cab3 |
| `etf-trend-forward-month-end.yml` | 50549415915 | 2026-12-19T22:43:17 | 90bf2d0e |
| `f821-gate.yml` | 50888726581 | 2026-12-21T20:11:35 | dc402f0e |
| `fast-stocks-competition.yml` | 45875933546 | 2026-11-26T18:26:27 | cbf73a45 |
| `fc-crypto-pro.yml` | 50919782920 | 2026-12-21T22:57:07 | 1fa5327c |
| `feature-signals-hourly.yml` | 50846054797 | 2026-12-21T16:27:14 | d25a9dc1 |
| `feature-stability-check.yml` | 50744958021 | 2026-12-21T06:41:29 | ed5772c3 |
| `feed-health.yml` | 50927248872 | 2026-12-21T23:39:30 | 736bbe96 |
| `fetch-movies.yml` | 45777474930 | 2026-11-26T07:43:43 | 94be968a |
| `fix-battleground.yml` | 50888726560 | 2026-12-21T20:11:35 | dc402f0e |
| `fix-ghost-cards.yml` | 45783171827 | 2026-11-26T08:26:28 | c6f27757 |
| `fix-survival.yml` | 50934270398 | 2026-12-22T00:22:08 | c7bc0a1a |
| `forex-agent.yml` | 50857886101 | 2026-12-21T17:27:02 | 3343320c |
| `forward-benchmark-ledger.yml` | 50764157790 | 2026-12-21T08:52:43 | d3493650 |
| `forward-ledger-sync.yml` | 50736900099 | 2026-12-21T05:39:32 | c5174e51 |
| `forward-observations-ingest.yml` | 50872187387 | 2026-12-21T18:42:45 | 209e167a |
| `forward-signal-scanner.yml` | 50917928004 | 2026-12-21T22:46:37 | 59f7241a |
| `forward-test-new-strategies.yml` | 50872548460 | 2026-12-21T18:44:43 | 2db7357c |
| `forward-tracking-v2.yml` | 50926381490 | 2026-12-21T23:34:24 | 67347580 |
| `forward_test.yml` | 50894790744 | 2026-12-21T20:43:43 | 5ce6c786 |
| `fred-macro-refresh.yml` | 50875678342 | 2026-12-21T19:01:32 | d4761b28 |
| `full-site-js-errors.yml` | 50742974980 | 2026-12-21T06:26:53 | 2fd64881 |
| `full-suite-timing.yml` | 50772106922 | 2026-12-21T09:39:44 | 73d8aa39 |
| `funding-rate-collector.yml` | 50704515888 | 2026-12-21T01:00:09 | fc29eb20 |
| `futures-agent.yml` | 50920197713 | 2026-12-21T22:59:38 | 229d0f41 |
| `fx-cost-overlap.yml` | 50840833974 | 2026-12-21T16:01:27 | 2b698b3b |
| `gate-config-emit.yml` | 50733020242 | 2026-12-21T05:09:08 | 41c9b9c1 |
| `genome-evolution.yml` | 50593120002 | 2026-12-20T06:49:25 | 3ede425c |
| `gha-failure-digest.yml` | 50916559265 | 2026-12-21T22:39:01 | ca154ae0 |
| `gha-health-audit.yml` | 50893895065 | 2026-12-21T20:38:58 | 8731ddf5 |
| `gha-log-archive.yml` | 50929024942 | 2026-12-21T23:50:06 | dd1892a9 |
| `gha-quality-framework.yml` | 50867464206 | 2026-12-21T18:17:32 | 30dfff73 |
| `gha-queue-audit.yml` | 50890096552 | 2026-12-21T20:18:49 | b59e3008 |
| `gha-skipped-run-gate.yml` | 50913890702 | 2026-12-21T22:24:29 | 893b0899 |
| `gha-stale-workflows-audit.yml` | 50734033499 | 2026-12-21T05:17:06 | 381985fb |
| `gha-summary-report.yml` | 50873805199 | 2026-12-21T18:51:28 | b4c29087 |
| `gha-workflow-audit.yml` | 50743850483 | 2026-12-21T06:33:14 | 1ad62256 |
| `gha-workflow-census.yml` | 50868252197 | 2026-12-21T18:21:46 | 871526cc |
| `ghcopilot-paper-monitor.yml` | 50924684316 | 2026-12-21T23:24:36 | 43430997 |
| `growth-stock-screener-daily.yml` | 50823331588 | 2026-12-21T14:33:16 | a46efd09 |
| `guard-bare-git-add.yml` | 50934270494 | 2026-12-22T00:22:08 | c7bc0a1a |
| `guard-ops-workflows.yml` | 50900924796 | 2026-12-21T21:15:48 | ee2d308f |
| `h004-backtest.yml` | 50743369263 | 2026-12-21T06:29:50 | 54fc50b2 |
| `h103-forward-logger.yml` | 46668893278 | 2026-12-01T14:34:12 | e02f3935 |
| `h323-equity-forward-driver.yml` | 50904526210 | 2026-12-21T21:34:38 | c7d2ee7d |
| `hc-parity.yml` | 50839916700 | 2026-12-21T15:56:49 | 81d87a3c |
| `hierarchical-bayes.yml` | 50714470276 | 2026-12-21T02:28:08 | 302074e3 |
| `hindsight-learner.yml` | 50923287577 | 2026-12-21T23:16:41 | fecd2f29 |
| `hoffman-tracker.yml` | 50867601421 | 2026-12-21T18:18:15 | a89382e9 |
| `honest-kill-switch.yml` | 50804391469 | 2026-12-21T12:50:09 | 88a02cac |
| `hourly-master-picks.yml` | 50928808595 | 2026-12-21T23:48:46 | 5ec6b948 |
| `hypothesis-registry-guard.yml` | 50520755914 | 2026-12-19T18:01:00 | 0894d8a7 |
| `hyro-bridge-regen.yml` | 50735900347 | 2026-12-21T05:31:39 | 25aa020d |
| `hyro-daily.yml` | 50807412588 | 2026-12-21T13:07:33 | 8f4a321d |
| `incidents-enhancements-nightly.yml` | 50731339510 | 2026-12-21T04:54:37 | badec5a9 |
| `incubator-pipeline.yml` | 50747011902 | 2026-12-21T06:56:29 | 730fa64a |
| `incubator-strategies.yml` | 50911997250 | 2026-12-21T22:14:22 | c75c774b |
| `index-creator-content.yml` | 50723931624 | 2026-12-21T03:50:43 | 1063f082 |
| `insider-trades-refresh.yml` | 50797305127 | 2026-12-21T12:08:58 | 079d7a32 |
| `kalshi-snapshot.yml` | 50869246102 | 2026-12-21T18:27:05 | ea5e9776 |
| `kimi-fetch-movies.yml` | 45777044885 | 2026-11-26T07:40:12 | fd5bfb22 |
| `kimi-goldmine-collector.yml` | 50911850581 | 2026-12-21T22:13:36 | 1d8006ba |
| `literal-secret-ratchet.yml` | 50934270629 | 2026-12-22T00:22:08 | c7bc0a1a |
| `live-monitor-refresh.yml` | 50928325002 | 2026-12-21T23:45:50 | e87449dc |
| `live_spike_trading.yml` | 50911727650 | 2026-12-21T22:12:56 | 099246b9 |
| `live_tracker.yml` | 50924764925 | 2026-12-21T23:25:03 | b6746e41 |
| `live_trading.yml` | 50933718346 | 2026-12-22T00:18:45 | 82a5505d |
| `live_trading_canada.yml` | 50889614593 | 2026-12-21T20:16:14 | bf07a1e4 |
| `low-score-tracker.yml` | 50923688145 | 2026-12-21T23:18:56 | 2f39495b |
| `luxalgo-signals.yml` | 50927654424 | 2026-12-21T23:41:53 | a1d7abf6 |
| `macd-rsi-m048-shadow-daily.yml` | 50924542717 | 2026-12-21T23:23:48 | 7773c89a |
| `market_beating.yml` | 50918407226 | 2026-12-21T22:49:21 | a3311d15 |
| `master-automation-scheduler.yml` | 50935384521 | 2026-12-22T00:28:58 | 1e79734d |
| `master-picks-health.yml` | 48221271100 | 2026-12-09T03:29:33 | c4bbd15e |
| `measure-test-costs.yml` | 48854529146 | 2026-12-11T19:06:01 | c3adeeae |
| `mega-mutation-tracker.yml` | 50927047662 | 2026-12-21T23:38:16 | be8cb11a |
| `meme-scanner-v2.yml` | 50925870752 | 2026-12-21T23:31:27 | 24b7c2eb |
| `mercury2-retrain.yml` | 50571297962 | 2026-12-20T02:37:11 | 593de0e5 |
| `mercury2-scan.yml` | 50928535892 | 2026-12-21T23:47:05 | 7512d500 |
| `meta-strategy.yml` | 50930206968 | 2026-12-21T23:57:23 | e0054c01 |
| `mirror-site.yml` | 50869620352 | 2026-12-21T18:29:07 | 424d9d60 |
| `missed-opportunity-scan.yml` | 50924717739 | 2026-12-21T23:24:47 | 43430997 |
| `ml-battleground-f.yml` | 50926300375 | 2026-12-21T23:33:56 | 67347580 |
| `ml-battleground-retrain.yml` | 50919296743 | 2026-12-21T22:54:22 | 98a63d7c |
| `ml-feedback-loop.yml` | 50867943244 | 2026-12-21T18:20:07 | ed4e2146 |
| `ml-feedback-retrain.yml` | 50799367926 | 2026-12-21T12:20:45 | 834cbf61 |
| `ml-forward-test.yml` | 50897243629 | 2026-12-21T20:56:39 | 8fc3fa48 |
| `ml-gatekeeper-train-ab.yml` | 50883369133 | 2026-12-21T19:42:40 | 6eabbfcf |
| `ml-health-monitor.yml` | 50934408058 | 2026-12-22T00:22:59 | c7bc0a1a |
| `ml-model-autotraining.yml` | 50871688049 | 2026-12-21T18:40:03 | a198bb9e |
| `ml-monthly-retrain.yml` | 46579478199 | 2026-12-01T04:57:37 | a6af9f09 |
| `ml-staleness-watchdog.yml` | 50813086248 | 2026-12-21T13:38:43 | 1db50f22 |
| `ml-strategy-reviver.yml` | 50935292709 | 2026-12-22T00:28:23 | 1e79734d |
| `model-picks-emission.yml` | 50707792045 | 2026-12-21T01:29:14 | 2fb8ce42 |
| `momentum-catcher.yml` | 50927901544 | 2026-12-21T23:43:21 | 9e8eeb3a |
| `momentum-scanner.yml` | 50894767674 | 2026-12-21T20:43:36 | 5ce6c786 |
| `momentum-tracker.yml` | 50930045554 | 2026-12-21T23:56:20 | a5d90512 |
| `money-ready-registry-gate.yml` | 50778339099 | 2026-12-21T10:15:48 | 69fcbc84 |
| `money-ready-snapshot.yml` | 50747128589 | 2026-12-21T06:57:22 | 730fa64a |
| `monthly-calibrator-refit.yml` | 48268953966 | 2026-12-09T09:15:57 | 512a0abc |
| `monthly-tournament.yml` | 46595792290 | 2026-12-01T07:07:14 | 74008ea0 |
| `multi-asset-scanner.yml` | 50928400648 | 2026-12-21T23:46:17 | e87449dc |
| `mutation-analysis-report.yml` | 50743641133 | 2026-12-21T06:31:40 | aa61fa6c |
| `mutation-lab.yml` | 50904810714 | 2026-12-21T21:36:05 | 53efbf90 |
| `mutation-lifecycle-runner.yml` | 50734327371 | 2026-12-21T05:19:24 | 7bc5bdec |
| `mysql-trading-sync.yml` | 50930344374 | 2026-12-21T23:58:16 | 0f05a38b |
| `mysql_dedup_fix.yml` | 45783239438 | 2026-11-26T08:26:57 | fabcb7ca |
| `news-video-healthcheck.yml` | 50898806439 | 2026-12-21T21:04:55 | d24c8a27 |
| `no-stale-db-passwords.yml` | 50864217614 | 2026-12-21T18:00:42 | 566c291f |
| `non-crypto-ab-test.yml` | 50878628495 | 2026-12-21T19:17:07 | 57ac8cc0 |
| `obi-snapshot.yml` | 50927644123 | 2026-12-21T23:41:49 | a1d7abf6 |
| `operator-review-today.yml` | 50751280695 | 2026-12-21T07:26:52 | d7df74d0 |
| `ops-db-egress-probe.yml` | 50881698120 | 2026-12-21T19:33:38 | 8a577458 |
| `ops-ftp-docroot-probe.yml` | 45793728964 | 2026-11-26T09:37:40 | 551d9f2b |
| `ops-ftp-docroot-test.yml` | 45883005741 | 2026-11-26T19:21:10 | 421a61a8 |
| `ops-ftp-locate.yml` | 45795145735 | 2026-11-26T09:46:52 | 0b41c4f0 |
| `ops-ftp-matrix.yml` | 48903581754 | 2026-12-12T00:09:17 | f01b888d |
| `ops-ftp-names.yml` | 45883908583 | 2026-11-26T19:28:33 | 092685d1 |
| `ops-ftp-php-test.yml` | 45883470956 | 2026-11-26T19:24:54 | e8f591e3 |
| `ops-htaccess-audit.yml` | 45884314421 | 2026-11-26T19:31:49 | 2f65d214 |
| `ops-won-rows-probe.yml` | 50899456883 | 2026-12-21T21:08:14 | a6d6e8b3 |
| `optimize-score-thresholds.yml` | 50720008125 | 2026-12-21T03:16:33 | 8f81ff49 |
| `outcome-resolver.yml` | 50928712017 | 2026-12-21T23:48:10 | 0e9dd724 |
| `overnight-mutations.yml` | 50434619066 | 2026-12-19T02:56:46 | 4a847ead |
| `panel-filename-guard.yml` | 50864217761 | 2026-12-21T18:00:42 | 566c291f |
| `paper-pilot-daily.yml` | 50812680121 | 2026-12-21T13:36:24 | a594d284 |
| `pead-shadow-collector.yml` | 50912037424 | 2026-12-21T22:14:34 | c75c774b |
| `peer-claim-verification.yml` | 50744817252 | 2026-12-21T06:40:28 | ed5772c3 |
| `penny-skyrocket-runner.yml` | 50824338064 | 2026-12-21T14:38:27 | 0843e7c9 |
| `php52-compat-lint.yml` | 49916807423 | 2026-12-16T22:06:46 | a7ecfe84 |
| `php52-gate.yml` | 45917775056 | 2026-11-27T00:37:10 | 9779be92 |
| `pick-data-quality-gate.yml` | 50898817706 | 2026-12-21T21:04:59 | d24c8a27 |
| `pick-flow-snapshot-fast.yml` | 45783312535 | 2026-11-26T08:27:29 | d0fd73b6 |
| `pick-funnel-nightly.yml` | 50729776188 | 2026-12-21T04:40:46 | 23b9d8e8 |
| `pick-monitor-30min.yml` | 50935000513 | 2026-12-22T00:26:34 | 7eb7d4a9 |
| `picks-now-live-pnl.yml` | 50924473956 | 2026-12-21T23:23:24 | 8eea987e |
| `picks-now-refresh.yml` | 50870094820 | 2026-12-21T18:31:34 | d302bf2e |
| `picks_dispatch.yml` | 48196924975 | 2026-12-09T00:32:25 | a6e99447 |
| `poc-picks-checkpoint.yml` | 45783318792 | 2026-11-26T08:27:31 | d0fd73b6 |
| `pod-emission-audit.yml` | 50733250731 | 2026-12-21T05:10:59 | 9f3951b5 |
| `pod-equity-breakout-emit.yml` | 45923973282 | 2026-11-27T01:41:11 | 5eee1f97 |
| `pod-h201-forward-clock.yml` | 50913544548 | 2026-12-21T22:22:39 | 9810b693 |
| `populate-alpha-macro-daily.yml` | 50899939518 | 2026-12-21T21:10:46 | 28042313 |
| `portfolio-tracker.yml` | 50922512670 | 2026-12-21T23:12:24 | a9455b84 |
| `portfolio-trackers.yml` | 50929000281 | 2026-12-21T23:49:57 | 9a882022 |
| `pre-spike-scan.yml` | 50822514689 | 2026-12-21T14:29:05 | 089c4ebe |
| `prediction-market-agents.yml` | 50912306760 | 2026-12-21T22:15:58 | e0d50f2d |
| `prediction-quality-tracker.yml` | 50871655734 | 2026-12-21T18:39:52 | a198bb9e |
| `prereg-denominator-guard.yml` | 48243801952 | 2026-12-09T06:26:49 | bf7f6c4c |
| `protected-path-guard.yml` | 50932888202 | 2026-12-22T00:13:42 | 9623339d |
| `proven-strategies-scanner.yml` | 50919188178 | 2026-12-21T22:53:45 | 038f385e |
| `provenance-verify.yml` | 50930128709 | 2026-12-21T23:56:53 | b9d44ad4 |
| `quan-engine-live.yml` | 50928488267 | 2026-12-21T23:46:49 | 7512d500 |
| `rapid-validation-CLAUDECODE_Feb152026.yml` | 50891212974 | 2026-12-21T20:24:48 | 336aa338 |
| `realtime-challenge.yml` | 50931221015 | 2026-12-22T00:03:39 | 21f9f8db |
| `recommended-portfolio.yml` | 50927791009 | 2026-12-21T23:42:41 | a1d7abf6 |
| `refresh-creator-updates.yml` | 50715961322 | 2026-12-21T02:41:06 | a212d192 |
| `refresh-top-movies.yml` | 50872834440 | 2026-12-21T18:46:10 | 2db7357c |
| `regime-detector.yml` | 50892946922 | 2026-12-21T20:33:57 | a9e76ac6 |
| `research-orchestrator.yml` | 50454950241 | 2026-12-19T06:33:17 | 4d84de1e |
| `resolver-step5-6-backfill.yml` | 45740917859 | 2026-11-26T02:13:01 | 573c53cf |
| `riseoftheclaw-weekly-backtest.yml` | 50576927733 | 2026-12-20T03:41:50 | 89db02cd |
| `robust-edge-miner.yml` | 50803363583 | 2026-12-21T12:44:04 | 7ea71975 |
| `rsi5070-forward-snapshot.yml` | 50753667214 | 2026-12-21T07:43:37 | 7bb51e24 |
| `runner-smoke-test-linux.yml` | 45907858271 | 2026-11-26T22:56:06 | 1ebee1e4 |
| `runner-smoke-test.yml` | 48180267447 | 2026-12-08T22:48:23 | 5ce62c86 |
| `schedule-guard-gate.yml` | 50934270515 | 2026-12-22T00:22:08 | c7bc0a1a |
| `schema-drift-audit.yml` | 50934457760 | 2026-12-22T00:23:16 | c141516b |
| `schema-drift-watchdog.yml` | 50774505133 | 2026-12-21T09:53:39 | 9147e13c |
| `sec-edgar-fetch.yml` | 50808515343 | 2026-12-21T13:13:36 | 7b20bd00 |
| `secret-rotation-check.yml` | 50750068544 | 2026-12-21T07:18:25 | fb33dc7d |
| `secret-rotation-reminder.yml` | 46615989161 | 2026-12-01T09:23:36 | 176d6c3a |
| `secret-scan.yml` | 50730255107 | 2026-12-21T04:45:03 | 026a1b2f |
| `self_optimizing_trading.yml` | 50889644319 | 2026-12-21T20:16:23 | 54568006 |
| `send-accountability-reminders.yml` | 48220431863 | 2026-12-09T03:22:52 | 705bbb80 |
| `sidecar-status-update.yml` | 50935493003 | 2026-12-22T00:29:38 | e545580e |
| `sign-coherence-gate.yml` | 50729486002 | 2026-12-21T04:38:16 | d21498bd |
| `signal-engine.yml` | 50927414167 | 2026-12-21T23:40:28 | 25c9d5df |
| `signal-integrator.yml` | 50924130711 | 2026-12-21T23:21:27 | dac74583 |
| `signal-quality-monitor.yml` | 50923174413 | 2026-12-21T23:16:02 | 00d08969 |
| `signal-recorder.yml` | 50926865655 | 2026-12-21T23:37:09 | 2170f0c4 |
| `signal_tracking.yml` | 50916393517 | 2026-12-21T22:38:04 | c0b2f4c2 |
| `simulation-picks-resolver.yml` | 50554207551 | 2026-12-19T23:32:22 | 81ec9cfd |
| `sleeve-daily.yml` | 50913296563 | 2026-12-21T22:21:20 | 18dfbb08 |
| `smart-picks-tracker.yml` | 50922646023 | 2026-12-21T23:13:08 | a9455b84 |
| `social-prediction-tracker.yml` | 50919561839 | 2026-12-21T22:55:51 | c7230f71 |
| `social_investigation.yml` | 50801552604 | 2026-12-21T12:33:32 | 55462730 |
| `specialized-scanners.yml` | 50904492329 | 2026-12-21T21:34:27 | c7d2ee7d |
| `spike-scanner.yml` | 50914456257 | 2026-12-21T22:27:30 | bc79231f |
| `sports-betting-refresh.yml` | 43779773270 | 2026-11-16T00:20:21 | 3f6be2ef |
| `sports-data-snapshots.yml` | 43780854109 | 2026-11-16T00:31:13 | 593d5662 |
| `sports-forensics-weekly.yml` | 42575069885 | 2026-11-09T06:45:58 | e8b3df9d |
| `sports-prediction-market-sync.yml` | 43756373683 | 2026-11-15T20:08:41 | 632b6852 |
| `sports-smoke-and-e2e.yml` | 43774227781 | 2026-11-15T23:20:00 | 55361e67 |
| `spy-data-refresh.yml` | 50746579523 | 2026-12-21T06:53:21 | ade1a89c |
| `stale-branch-cleanup.yml` | 50745674471 | 2026-12-21T06:46:44 | 3c408b51 |
| `stock-picks-writer.yml` | 50812329295 | 2026-12-21T13:34:31 | 0d59784f |
| `stocks-daily-stocksunify.yml` | 50904825543 | 2026-12-21T21:36:10 | 53efbf90 |
| `stocks-daily.yml` | 50906496945 | 2026-12-21T21:45:02 | b1ce547a |
| `stocksunify2-ledger-port.yml` | 50903011419 | 2026-12-21T21:26:38 | d1097145 |
| `stocksunify2-pull.yml` | 50809111576 | 2026-12-21T13:16:48 | 80cdca6b |
| `strategy-exploration.yml` | 50799403450 | 2026-12-21T12:20:58 | 834cbf61 |
| `strategy-forward-tester.yml` | 50918203041 | 2026-12-21T22:48:11 | 3a7ff52c |
| `strategy-funnel-hourly.yml` | 50926028600 | 2026-12-21T23:32:22 | 67347580 |
| `strategy-health-monitor.yml` | 50893515544 | 2026-12-21T20:36:55 | 106a0ab7 |
| `strategy-health-report.yml` | 50764177029 | 2026-12-21T08:52:50 | d3493650 |
| `strategy-hub-db-publish.yml` | 50925139102 | 2026-12-21T23:27:12 | d1b39a73 |
| `strategy-perf-by-class-rebuild.yml` | 50807980603 | 2026-12-21T13:10:40 | 0408ee19 |
| `strategy-tribunal.yml` | 50320894297 | 2026-12-18T14:57:14 | 1fb294b7 |
| `sustained-gainer-scan.yml` | 50930250933 | 2026-12-21T23:57:40 | e0054c01 |
| `swarm-janitor.yml` | 50727117904 | 2026-12-21T04:18:24 | 5aae7c3a |
| `swarm-pick-review.yml` | 49458565792 | 2026-12-15T03:53:08 | ceef5d0c |
| `swarm-sync-v2.yml` | 50935494420 | 2026-12-22T00:29:38 | e545580e |
| `swing_screener_daily.yml` | 50820199607 | 2026-12-21T14:17:08 | 1a04a732 |
| `system-health-check.yml` | 50916851018 | 2026-12-21T22:40:40 | 098b8dd1 |
| `test-fast.yml` | 45783502986 | 2026-11-26T08:28:50 | 90619baf |
| `test-portfolios.yml` | 50924056128 | 2026-12-21T23:21:01 | dac74583 |
| `top-gainers-scan.yml` | 50882277018 | 2026-12-21T19:36:39 | 6eabbfcf |
| `torontoevent-algorithm-refresh.yml` | 47641426488 | 2026-12-06T11:00:18 | 4375462a |
| `torontoevent-backtest-and-deploy.yml` | 50908145698 | 2026-12-21T21:53:48 | b3a15872 |
| `torontoevent-deploy-competition.yml` | 50924679287 | 2026-12-21T23:24:35 | 43430997 |
| `torontoevent-deploy-live-monitor.yml` | 49916807382 | 2026-12-16T22:06:46 | a7ecfe84 |
| `torontoevent-goldmine-tracker.yml` | 50867449805 | 2026-12-21T18:17:27 | 30dfff73 |
| `torontoevent-rapid-validation.yml` | 50931281664 | 2026-12-22T00:04:01 | 21f9f8db |
| `torontoevent-spike-scanner.yml` | 50933154824 | 2026-12-22T00:15:20 | 9623339d |
| `tribunal-runtime-gate.yml` | 45758285417 | 2026-11-26T04:55:51 | fc60e928 |
| `tv-paper-tpsl-watchdog.yml` | 50922781638 | 2026-12-21T23:13:52 | 3dd19d19 |
| `tv-strategy-scanner.yml` | 50891537731 | 2026-12-21T20:26:28 | 9265458f |
| `ueps-pick-runner.yml` | 50894972038 | 2026-12-21T20:44:40 | c277984e |
| `ueps_smoke_tests.yml` | 45783534142 | 2026-11-26T08:29:03 | 37acb07e |
| `universe-expander.yml` | 50891546142 | 2026-12-21T20:26:31 | 9265458f |
| `update-creator-news.yml` | 50916100719 | 2026-12-21T22:36:25 | 8c584396 |
| `validate-hf-asset-class.yml` | 50745957357 | 2026-12-21T06:48:49 | 0d47b085 |
| `validation-gates.yml` | 50803742399 | 2026-12-21T12:46:14 | 14d9eaf6 |
| `value_resolver_quarterly.yml` | 45783540507 | 2026-11-26T08:29:06 | 37acb07e |
| `value_screener_weekly.yml` | 50745298972 | 2026-12-21T06:44:01 | 9eb6d013 |
| `verification-tests.yml` | 50864230100 | 2026-12-21T18:00:46 | 0601cea3 |
| `verified-pilot-daily.yml` | 50747120220 | 2026-12-21T06:57:18 | 730fa64a |
| `volatile-alt-scanner.yml` | 50924765039 | 2026-12-21T23:25:03 | b6746e41 |
| `walk-forward-backtest.yml` | 50601039936 | 2026-12-20T08:18:39 | 9e52585b |
| `walkforward-gate.yml` | 50351524057 | 2026-12-18T17:38:06 | 83ee6c3e |
| `weekly-filter.yml` | 50742944103 | 2026-12-21T06:26:39 | 2fd64881 |
| `weekly-scorecard.yml` | 50744000288 | 2026-12-21T06:34:24 | e97d3a55 |
| `weekly-strategy-scorecard.yml` | 50559854578 | 2026-12-20T00:32:32 | 823e5fc4 |
| `what-worked-insights.yml` | 50896327049 | 2026-12-21T20:51:47 | 6f4b5707 |
| `winner-pattern-scanner.yml` | 50929559195 | 2026-12-21T23:53:22 | e05d2c87 |
| `won-pnl-contradiction-backfill.yml` | 47817781673 | 2026-12-07T12:13:10 | 0d1a8d93 |
| `workflow-lint.yml` | 50934270528 | 2026-12-22T00:22:08 | c7bc0a1a |
| `workflow-pythonpath-guard.yml` | 50934270530 | 2026-12-22T00:22:08 | c7bc0a1a |
| `worldclass-pipeline.yml` | 50895142786 | 2026-12-21T20:45:32 | 8428f855 |
| `wsl-runner-manager.yml` | 48165216814 | 2026-12-08T21:26:30 | b0111cbf |
| `zero-job-run-guard.yml` | 50924942559 | 2026-12-21T23:26:03 | c8855a7c |

## No main run at all (unexercised, not green)

| workflow |
|---|
| `_schedule-fields.yml` |
| `copilot` |
| `db-password-leak-guard.yml` |
| `db-secret-scan.yml` |
| `dependabot-updates` |
| `gha-scan-job.yml` |
| `masking-policy-lint.yml` |
| `mermaid-test-deploy.yml` |
| `ops-arm64-fleet-validation.yml` |
| `ops-laptop-ssh-setup.yml` |
| `ops-laptop-ssh-tunnel.yml` |
| `ops-laptop-wsl-addkey.yml` |
| `ops-laptop-wsl-probe.yml` |
| `pages-build-deployment` |
| `quant-auditor-fast-pr.yml` |
| `queue-probe-max.yml` |
| `queue-probe-single.yml` |
| `resolver-step7-apply.yml` |
| `strategy-performance-no-regression.yml` |
| `update-graph` |

## Non-green, non-red

| workflow | verdict | run id |
|---|---|---|
| `ai-tournament-pipeline.yml` | SKIPPED | 48101686557 |
| `alpha-trend-catcher.yml` | IN_PROGRESS | 50935405114 |
| `automated-reporting.yml` | CANCELLED | 50772420241 |
| `claude-gainer-tracker.yml` | IN_PROGRESS | 50935304168 |
| `consensus-outcome-tracker.yml` | IN_PROGRESS | 50935270858 |
| `copy-trader-intelligence.yml` | IN_PROGRESS | 50919735811 |
| `cross-aggregator.yml` | PENDING | 50932377706 |
| `deploy-fte-index.yml` | SKIPPED | 50780979849 |
| `deploy-riseoftheclaw.yml` | QUEUED | 50935474056 |
| `discord-bot.yml` | CANCELLED | 48197059481 |
| `gainer-predictor.yml` | IN_PROGRESS | 50935287942 |
| `genome-daily-pipeline.yml` | IN_PROGRESS | 50935468631 |
| `gha-job-census.yml` | IN_PROGRESS | 50935466564 |
| `hub-sync.yml` | IN_PROGRESS | 50935501662 |
| `meme-scanner.yml` | IN_PROGRESS | 50935482894 |
| `now-scanner.yml` | IN_PROGRESS | 50935492178 |
| `ops-log-audit.yml` | IN_PROGRESS | 50935544992 |
| `penny-stock-picks.yml` | CANCELLED | 50799117762 |
| `polymarket-signals.yml` | IN_PROGRESS | 50934700141 |
| `qa-market-validation.yml` | IN_PROGRESS | 50934313509 |
| `queue-reaper-selftest.yml` | CANCELLED | 47993546618 |
| `quick-guess-ml.yml` | IN_PROGRESS | 50935425251 |
| `real_2hour_challenge.yml` | CANCELLED | 48223425766 |
| `regime-terminal.yml` | IN_PROGRESS | 50935503263 |
| `skyrocket-detector.yml` | IN_PROGRESS | 50935514015 |
| `smart-money-tracker.yml` | CANCELLED | 50789563491 |
| `sports-clv-closing-capture.yml` | IN_PROGRESS | 50935665619 |
| `statistical_validation.yml` | CANCELLED | 50703299306 |
| `taste-profile-scan.yml` | CANCELLED | 50577102292 |
| `worldclass-intelligence.yml` | CANCELLED | 50790965331 |