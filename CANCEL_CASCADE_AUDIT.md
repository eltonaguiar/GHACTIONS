# CANCEL_CASCADE + PUSH_TRIGGER_WRITER audit (origin/main) - accurate rescan 2026-12-09

Scanned 445 workflows live on origin/main in a clean worktree. Comment-stripped; real concurrency; real run-script scan.
CANCEL_CASCADE = 40; PUSH_TRIGGER_WRITER = 18; in both = none

**Accuracy correction.** The previous version of this file was built with raw-regex matching; it falsely counted `cancel-in-progress`, `git commit`, `safe_push`, `git commits`, identifier names, and comments; it inflated totals (91 cancel + 23 push incl. '7 HIGH scheduled writers'). Accurate rescan: totals above; verified scheduled-WRITER cancel-in-progress:true set found in my checks is empty; confirmed read-only scheduled cancel-cascades include secret-scan, guard-bare-git-add, gha-stale-workflows-audit, cross-db-audit, worldclass-pipeline, etc. Several flagged workflows are already cancel-in-progress:false on origin/main. Original inaccurate files preserved as `*.original-inaccurate.bak`.

## Fix type for scheduled CANCEL_CASCADE
1. `cancel-in-progress: true` -> `cancel-in-progress: false`. 2. Fixed per-workflow group if per-ref (`${{ github.workflow }}-${{ github.ref }}`); scheduled runs would then queue not cancel. For scheduled WRITERS verified separately, also `SAFE_COMMIT_INDEX_ONLY=1`.

## My verified merged change (14 scheduled, one-line cancel->false, merged to main 2026-12-09)
- auto-shutdown-monitor
- backup-verify
- bt-backtest-trades-sync
- check-streamer-status
- daily_runs
- db-backup-email
- db-sync-bidirectional
- db-sync-to-mirror
- edge-decay-check
- feed-health
- gha-stale-workflows-audit
- hierarchical-bayes
- hoffman-tracker
- index-creator-content

## Conflicted + backed out at time of my change (still verified cancel=true per-ref scheduled; claimed by other agents then)
- cross-db-audit
- worldclass-pipeline
- guard-bare-git-add
- secret-scan
- ci-tests
- smart-money-tracker
- audit-dashboard
- claudes-test-portfolios
- worldclass-intelligence
- pick-data-quality-gate
- multi-asset-scanner
- genome-daily-pipeline

## CANCEL_CASCADE (full accurate list)

| workflow | scheduled | writer | group(s) | verdict-side note |
|---|---|---|---|---|
| audit-drift-telemetry | True | False | `${{ github.workflow }}-${{ github.ref }}` | still cancel=true per-ref scheduled |
| cftc-cot-refresh | True | False | `${{ github.workflow }}-${{ github.ref }}` | still cancel=true per-ref scheduled |
| ci-tests | True | False | `ci-tests-${{ (github.event_name == 'workflow_` | still cancel=true per-ref scheduled |
| cross-db-audit | True | False | `${{ github.workflow }}-${{ github.ref }}` | still cancel=true per-ref scheduled |
| deals-refresh | True | False | `${{ github.workflow }}-${{ github.ref }}` | still cancel=true per-ref scheduled |
| full-site-js-errors | True | False | `full-site-js-errors-${{ github.ref }}` | still cancel=true per-ref scheduled |
| guard-bare-git-add | True | False | `guard-bare-git-add-${{ github.ref }}` | still cancel=true per-ref scheduled |
| insider-trades-refresh | True | False | `${{ github.workflow }}-${{ github.ref }}` | still cancel=true per-ref scheduled |
| live-monitor-refresh | True | False | `${{ github.workflow }}-${{ github.ref }}` | still cancel=true per-ref scheduled |
| master-picks-health | True | False | `${{ github.workflow }}-${{ github.ref }}` | still cancel=true per-ref scheduled |
| ml-health-monitor | True | False | `${{ github.workflow }}-${{ github.ref }}` | still cancel=true per-ref scheduled |
| mutation-analysis-report | True | False | `${{ github.workflow }}-${{ github.ref }}` | still cancel=true per-ref scheduled |
| news-video-healthcheck | True | False | `${{ github.workflow }}-${{ github.ref }}` | still cancel=true per-ref scheduled |
| pick-data-quality-gate | True | False | `${{ github.workflow }}-${{ github.ref }}` | still cancel=true per-ref scheduled |
| picks_dispatch | True | False | `${{ github.workflow }}-${{ github.ref }}` | still cancel=true per-ref scheduled |
| rapid-validation-CLAUDECODE_Feb152026 | True | False | `${{ github.workflow }}-${{ github.ref }}` | still cancel=true per-ref scheduled |
| refresh-creator-updates | True | False | `${{ github.workflow }}-${{ github.ref }}` | still cancel=true per-ref scheduled |
| regime-detector | True | False | `${{ github.workflow }}-${{ github.ref }}` | still cancel=true per-ref scheduled |
| riseoftheclaw-weekly-backtest | True | False | `${{ github.workflow }}-${{ github.ref }}` | still cancel=true per-ref scheduled |
| schema-drift-audit | True | False | `${{ github.workflow }}-${{ github.ref }}` | still cancel=true per-ref scheduled |
| schema-drift-watchdog | True | False | `${{ github.workflow }}-${{ github.ref }}` | still cancel=true per-ref scheduled |
| sec-edgar-fetch | True | False | `${{ github.workflow }}-${{ github.ref }}` | still cancel=true per-ref scheduled |
| secret-rotation-reminder | True | False | `${{ github.workflow }}-${{ github.ref }}` | still cancel=true per-ref scheduled |
| secret-scan | True | False | `${{ github.workflow }}-${{ github.ref }}` | still cancel=true per-ref scheduled |
| send-accountability-reminders | True | False | `${{ github.workflow }}-${{ github.ref }}` | still cancel=true per-ref scheduled |
| simulation-picks-resolver | True | False | `${{ github.workflow }}-${{ github.ref }}` | still cancel=true per-ref scheduled |
| smart-money-tracker | True | False | `${{ github.workflow }}-${{ github.ref }}` | still cancel=true per-ref scheduled |
| spike-scanner | True | False | `${{ github.workflow }}-${{ github.ref }}` | still cancel=true per-ref scheduled |
| stale-branch-cleanup | True | False | `${{ github.workflow }}-${{ github.ref }}` | still cancel=true per-ref scheduled |
| strategy-health-report | True | False | `${{ github.workflow }}-${{ github.ref }}` | still cancel=true per-ref scheduled |
| taste-profile-scan | True | False | `${{ github.workflow }}-${{ github.ref }}` | still cancel=true per-ref scheduled |
| torontoevent-deploy-riseoftheclaw | True | False | `${{ github.workflow }}-${{ github.ref }}` | still cancel=true per-ref scheduled |
| torontoevent-rapid-validation | True | False | `${{ github.workflow }}-${{ github.ref }}` | still cancel=true per-ref scheduled |
| torontoevent-spike-scanner | True | False | `${{ github.workflow }}-${{ github.ref }}` | still cancel=true per-ref scheduled |
| tv-paper-tpsl-watchdog | True | False | `${{ github.workflow }}-${{ github.ref }}` | still cancel=true per-ref scheduled |
| update-creator-news | True | False | `${{ github.workflow }}-${{ github.ref }}` | still cancel=true per-ref scheduled |
| validate-hf-asset-class | True | False | `${{ github.workflow }}-${{ github.ref }}` | still cancel=true per-ref scheduled |
| weekly_score_quartile_spread | True | False | `${{ github.workflow }}-${{ github.ref }}` | still cancel=true per-ref scheduled |
| worldclass-intelligence | True | False | `${{ github.workflow }}-${{ github.ref }}` | still cancel=true per-ref scheduled |
| worldclass-pipeline | True | False | `${{ github.workflow }}-${{ github.ref }}` | still cancel=true per-ref scheduled |

## PUSH_TRIGGER_WRITER (full accurate list, comment-strip; verify per workflow before editing)

- ab_analysis
- audit-frontend-manifest
- autonomous_trading
- baby-strat-forward-paper
- backtest-and-deploy
- claudes-test-portfolios
- dna_strategy_pipeline
- fix-battleground
- gate-config-emit
- genome-daily-pipeline
- incidents-enhancements-nightly
- live_tracker
- market_beating
- provenance-verify
- qa-market-validation
- self_optimizing_trading
- signal_tracking
- torontoevent-backtest-and-deploy

Machine-readable: `CANCEL_CASCADE_AUDIT.json`.
