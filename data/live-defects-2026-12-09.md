# Live defect scan (origin/main) - 2026-12-09

445 workflows on origin/main scanned; **432 flagged** (0 missing from main). Read live via `git show origin/main:<path>` — NOT the corpus snapshot.

## Counts by defect

| Code | Count | Draft fix |
|---|---|---|
| MISSING_SHELL_BASH | 418 | Add shell: bash + set -euo pipefail to run steps |
| IF_ALWAYS | 91 | Remove if: always() from verification steps; it suppresses errors |
| CONTINUE_ON_ERROR | 74 | Annotate with ::warning or # silent-ok; or replace with if: failed() |
| CANCEL_CASCADE | 63 | Use fixed group name |
| PUSH_TRIGGER_WRITER | 23 | Remove push trigger on committing workflow |
| UNPINNED_ACTIONS | 11 | Pin actions to full SHA or @vX.Y.Z |
| WRITER_NO_CONCURRENCY | 6 | Add named concurrency group |
| NO_TIMEOUT | 4 | Add timeout-minutes |

## Highest-risk (HIGH class) workflows

| Slug | Path | Flags |
|---|---|---|
| `_dynamic-runner-template` | `.github/workflows/_dynamic-runner-template.yml` | UNPINNED_ACTIONS |
| `_schedule-fields` | `.github/workflows/_schedule-fields.yml` | MISSING_SHELL_BASH, UNPINNED_ACTIONS |
| `ab_analysis` | `.github/workflows/ab_analysis.yml` | CONTINUE_ON_ERROR, MISSING_SHELL_BASH, PUSH_TRIGGER_WRITER |
| `adaptive-trust-tuner` | `.github/workflows/adaptive-trust-tuner.yml` | UNPINNED_ACTIONS |
| `audit-frontend-manifest` | `.github/workflows/audit-frontend-manifest.yml` | MISSING_SHELL_BASH, PUSH_TRIGGER_WRITER |
| `automated-reporting` | `.github/workflows/automated-reporting.yml` | MISSING_SHELL_BASH, UNPINNED_ACTIONS |
| `autonomous_trading` | `.github/workflows/autonomous_trading.yml` | MISSING_SHELL_BASH, PUSH_TRIGGER_WRITER |
| `baby-strat-forward-paper` | `.github/workflows/baby-strat-forward-paper.yml` | CONTINUE_ON_ERROR, MISSING_SHELL_BASH, PUSH_TRIGGER_WRITER |
| `backtest-and-deploy` | `.github/workflows/backtest-and-deploy.yml` | MISSING_SHELL_BASH, PUSH_TRIGGER_WRITER |
| `battle_test.yml.retired` | `.github/workflows/battle_test.yml.retired` | MISSING_SHELL_BASH, PUSH_TRIGGER_WRITER |
| `ci-tests` | `.github/workflows/ci-tests.yml` | CONTINUE_ON_ERROR, IF_ALWAYS, MISSING_SHELL_BASH, PUSH_TRIGGER_WRITER, CANCEL_CASCADE |
| `claude-gainer-tracker` | `.github/workflows/claude-gainer-tracker.yml` | MISSING_SHELL_BASH, UNPINNED_ACTIONS |
| `claudes-test-portfolios` | `.github/workflows/claudes-test-portfolios.yml` | CONTINUE_ON_ERROR, MISSING_SHELL_BASH, PUSH_TRIGGER_WRITER |
| `consensus-outcome-tracker` | `.github/workflows/consensus-outcome-tracker.yml` | UNPINNED_ACTIONS |
| `forward-test-daily.yml.disabled` | `.github/workflows/disabled/forward-test-daily.yml.disabled` | MISSING_SHELL_BASH, WRITER_NO_CONCURRENCY |
| `ml-battleground-abc-pilots.yml.retired` | `.github/workflows/disabled/ml-battleground-abc-pilots.yml.retired` | MISSING_SHELL_BASH, WRITER_NO_CONCURRENCY |
| `mysql-q001-sync.yml.disabled` | `.github/workflows/disabled/mysql-q001-sync.yml.disabled` | MISSING_SHELL_BASH, WRITER_NO_CONCURRENCY, NO_TIMEOUT |
| `paper-trading.yml.retired` | `.github/workflows/disabled/paper-trading.yml.retired` | MISSING_SHELL_BASH, WRITER_NO_CONCURRENCY |
| `torontoevent-backtest-and-deploy-ROOCODE.yml.disabled` | `.github/workflows/disabled/torontoevent-backtest-and-deploy-ROOCODE.yml.disabled` | MISSING_SHELL_BASH, WRITER_NO_CONCURRENCY, PUSH_TRIGGER_WRITER, NO_TIMEOUT |
| `dna_strategy_pipeline` | `.github/workflows/dna_strategy_pipeline.yml` | IF_ALWAYS, MISSING_SHELL_BASH, PUSH_TRIGGER_WRITER |
| `fix-battleground` | `.github/workflows/fix-battleground.yml` | MISSING_SHELL_BASH, PUSH_TRIGGER_WRITER |
| `gate-config-emit` | `.github/workflows/gate-config-emit.yml` | MISSING_SHELL_BASH, PUSH_TRIGGER_WRITER |
| `genome-daily-pipeline` | `.github/workflows/genome-daily-pipeline.yml` | CONTINUE_ON_ERROR, IF_ALWAYS, MISSING_SHELL_BASH, PUSH_TRIGGER_WRITER |
| `gha-scan-job` | `.github/workflows/gha-scan-job.yml` | MISSING_SHELL_BASH, WRITER_NO_CONCURRENCY |
| `guard-bare-git-add` | `.github/workflows/guard-bare-git-add.yml` | MISSING_SHELL_BASH, PUSH_TRIGGER_WRITER, CANCEL_CASCADE |
| `incidents-enhancements-nightly` | `.github/workflows/incidents-enhancements-nightly.yml` | MISSING_SHELL_BASH, PUSH_TRIGGER_WRITER |
| `kimi-feb172026-live` | `.github/workflows/kimi-feb172026-live.yml` | IF_ALWAYS, MISSING_SHELL_BASH, UNPINNED_ACTIONS |
| `live_tracker` | `.github/workflows/live_tracker.yml` | MISSING_SHELL_BASH, PUSH_TRIGGER_WRITER |
| `market_beating` | `.github/workflows/market_beating.yml` | MISSING_SHELL_BASH, PUSH_TRIGGER_WRITER |
| `protected-path-guard` | `.github/workflows/protected-path-guard.yml` | MISSING_SHELL_BASH, PUSH_TRIGGER_WRITER |
| `provenance-verify` | `.github/workflows/provenance-verify.yml` | IF_ALWAYS, MISSING_SHELL_BASH, PUSH_TRIGGER_WRITER |
| `qa-market-validation` | `.github/workflows/qa-market-validation.yml` | CONTINUE_ON_ERROR, IF_ALWAYS, MISSING_SHELL_BASH, PUSH_TRIGGER_WRITER |
| `self_optimizing_trading` | `.github/workflows/self_optimizing_trading.yml` | MISSING_SHELL_BASH, PUSH_TRIGGER_WRITER |
| `signal_tracking` | `.github/workflows/signal_tracking.yml` | MISSING_SHELL_BASH, PUSH_TRIGGER_WRITER |
| `smart-money-tracker` | `.github/workflows/smart-money-tracker.yml` | CONTINUE_ON_ERROR, IF_ALWAYS, MISSING_SHELL_BASH, UNPINNED_ACTIONS, CANCEL_CASCADE |
| `torontoevent-backtest-and-deploy` | `.github/workflows/torontoevent-backtest-and-deploy.yml` | MISSING_SHELL_BASH, UNPINNED_ACTIONS, PUSH_TRIGGER_WRITER |
| `worldclass-intelligence` | `.github/workflows/worldclass-intelligence.yml` | CONTINUE_ON_ERROR, MISSING_SHELL_BASH, UNPINNED_ACTIONS, CANCEL_CASCADE |
| `worldclass-pipeline` | `.github/workflows/worldclass-pipeline.yml` | CONTINUE_ON_ERROR, IF_ALWAYS, MISSING_SHELL_BASH, UNPINNED_ACTIONS, CANCEL_CASCADE |

Regenerate: `python tools/live_defect_scan.py`.
