# Scheduled priority matrix - 2026-12-09

27 scheduled workflows with avg >= 10 min/run, ordered by defect score
(failure >= 10%: +3; max job >= 30 min: +2; cancel cascade: +2; no pip cache: +1;
silent continue-on-error: +1; latest run skipped: +1).

| # | Score | Workflow | Max job min | Avg/run | Fail% | Runs | Codes |
|---|---|---|---|---|---|---|---|
| 1 | 6 | `audit-dashboard` | 110.2 | 74.3 | 27.27 | 76 | CONTINUE_ON_ERROR |
| 2 | 6 | `genome-daily-pipeline` | 30.2 | 26.0 | 13.04 | 75 | PUSH_TRIGGER_WRITER, CONTINUE_ON_ERROR |
| 3 | 4 | `copy-trader-intelligence` | 40.7 | 26.8 | 2.13 | 252 | PIP_NO_CACHE, CONTINUE_ON_ERROR |
| 4 | 4 | `picks-now-refresh` | 23.1 | 15.2 | 0.0 | 24 | CANCEL_CASCADE, PIP_NO_CACHE, CONTINUE_ON_ERROR |
| 5 | 3 | `2hour_challenge` | 122.5 | 122.2 | 0.0 | 6 | PIP_NO_CACHE |
| 6 | 3 | `alpha-engine-live` | 59.4 | 53.0 | 0.0 | 106 | CONTINUE_ON_ERROR |
| 7 | 3 | `strategy-exploration` | 51.8 | 37.6 | 0.0 | 20 | PIP_NO_CACHE |
| 8 | 3 | `ml-monthly-retrain` | 42.4 | 43.0 | 0.0 | 1 | PIP_NO_CACHE |
| 9 | 3 | `taste-profile-scan` | 16.6 | 17.0 | 0.0 | 1 | CANCEL_CASCADE, PIP_NO_CACHE |
| 10 | 3 | `worldclass-pipeline` | 4.8 | 11.8 | 0.0 | 11 | CANCEL_CASCADE, CONTINUE_ON_ERROR |
| 11 | 2 | `discord-bot` | 342.0 | 343.6 | 0.0 | 33 | - |
| 12 | 2 | `dynamic-alpha-engine` | 44.7 | 33.0 | 0.0 | 97 | - |
| 13 | 2 | `mirror-site` | 41.5 | 30.0 | 0.0 | 32 | - |
| 14 | 2 | `alpha-engine-fast` | 37.1 | 29.6 | 0.0 | 206 | - |
| 15 | 2 | `baby-strat-forward-paper` | 26.3 | 20.1 | 0.0 | 199 | PUSH_TRIGGER_WRITER, PIP_NO_CACHE, CONTINUE_ON_ERROR |
| 16 | 2 | `live_spike_trading` | 19.4 | 15.0 | 0.0 | 97 | PIP_NO_CACHE, CONTINUE_ON_ERROR |
| 17 | 2 | `refresh-creator-updates` | 18.2 | 15.6 | 0.0 | 8 | CANCEL_CASCADE |
| 18 | 2 | `ueps-pick-runner` | 14.4 | 13.0 | 0.0 | 49 | PIP_NO_CACHE, CONTINUE_ON_ERROR |
| 19 | 2 | `value_screener_weekly` | 12.6 | 13.0 | 0.0 | 1 | PIP_NO_CACHE, CONTINUE_ON_ERROR |
| 20 | 1 | `ai-tournament-price-tracker` | 20.6 | 22.1 | 0.0 | 7 | PIP_NO_CACHE |
| 21 | 1 | `gainer-predictor` | 19.3 | 14.1 | 0.0 | 374 | PIP_NO_CACHE |
| 22 | 1 | `genome-evolution` | 18.1 | 19.0 | 0.0 | 1 | PIP_NO_CACHE |
| 23 | 1 | `mercury2-retrain` | 15.8 | 16.0 | 0.0 | 1 | PIP_NO_CACHE |
| 24 | 1 | `gha-queue-audit` | 1.3 | 12.2 | 0.0 | 53 | PIP_NO_CACHE |
| 25 | 0 | `mutation-lab` | 14.5 | 13.6 | 0.0 | 66 | - |
| 26 | 0 | `branch-large-file-dup-guard` | 12.4 | 185.2 | 0.0 | 4 | - |
| 27 | 0 | `dna_strategy_pipeline` | 3.2 | 10.4 | 0.0 | 56 | PUSH_TRIGGER_WRITER |

## Coverage of the scheduled set

- Long-run scheduled reviewed (avg >= 10 min): **27**
- With pip cache missing: **15**
- With cancel cascade: **4**
- With silent continue-on-error: **10**
- With failure rate >= 10%: **2**

Next: non-scheduled active workflows (recent or frequently run) are covered by
`workflow-audit-2026-12-09.md` (67 active non-scheduled) and `static-defects-2026-12-09.md`.
