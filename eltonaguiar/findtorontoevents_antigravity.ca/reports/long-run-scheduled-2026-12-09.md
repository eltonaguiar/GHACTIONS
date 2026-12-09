# Long-running scheduled workflows — 2026-12-09

27 scheduled workflows with avg >= 10 min/run. Ranked by the **longest single job log** (measured from the log's own timestamps), then by average minutes.

A long job is not automatically a defect — but every row here is a candidate for a timeout, a split, a cache, or a concurrency group. `max job` is the slowest retained job; `avg/run` is the usage export.

| # | Workflow | Branch | Max job (min) | Avg/run (min) | Total min | Runs | Fail% | Q | Cost signals |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `discord-bot` | main | **342.0** | 343.6 | 11338.0 | 33 | 0.0 | Q4 | install:10, wait:10, timeout:10, download:15 |
| 2 | `2hour_challenge` | main | **122.5** | 122.2 | 733.0 | 6 | 0.0 | Q4 | retry:1, install:3, wait:4, download:89 |
| 3 | `audit-dashboard` | main | **110.2** | 74.3 | 5649.0 | 76 | 27.27 | Q3 | sleep:6, retry:75, install:139, wait:12, timeout:532, download:71 |
| 4 | `alpha-engine-live` | main | **59.4** | 53.0 | 5620.0 | 106 | 0.0 | Q2 | sleep:9, retry:48, install:34, wait:22, timeout:162, download:547 |
| 5 | `strategy-exploration` | main | **51.8** | 37.6 | 753.0 | 20 | 0.0 | Q4 | retry:4, install:8, wait:12, timeout:16, download:5 |
| 6 | `dynamic-alpha-engine` | main | **44.7** | 33.0 | 3205.0 | 97 | 0.0 | Q4 | retry:19, install:28, wait:42, timeout:190, download:725 |
| 7 | `ml-monthly-retrain` | main | **42.4** | 43.0 | 43.0 | 1 | 0.0 | Q4 | retry:1, install:4, wait:2, download:138 |
| 8 | `mirror-site` | main | **41.5** | 30.0 | 959.0 | 32 | 0.0 | Q4 | sleep:2, retry:4, install:4, wait:10, timeout:10, download:6 |
| 9 | `copy-trader-intelligence` | main | **40.7** | 26.8 | 6750.0 | 252 | 2.13 | Q2 | retry:55, install:36, wait:38, timeout:19, download:469 |
| 10 | `alpha-engine-fast` | main | **37.1** | 29.6 | 6103.0 | 206 | 0.0 | Q2 | retry:18, install:83, wait:36, timeout:176, download:288 |
| 11 | `genome-daily-pipeline` | main | **30.2** | 26.0 | 1947.0 | 75 | 13.04 | Q3 | retry:13, install:36, wait:72, timeout:2, download:74 |
| 12 | `baby-strat-forward-paper` | main | **26.3** | 20.1 | 4009.0 | 199 | 0.0 | Q2 | retry:44, install:76, wait:38, timeout:1, download:2451 |
| 13 | `picks-now-refresh` | main | **23.1** | 15.2 | 365.0 | 24 | 0.0 | Q4 | retry:6, install:6, wait:8, timeout:6, download:2 |
| 14 | `ai-tournament-price-tracker` | main | **20.6** | 22.1 | 155.0 | 7 | 0.0 | Q4 | sleep:2, retry:2, install:4, wait:4, download:2 |
| 15 | `live_spike_trading` | main | **19.4** | 15.0 | 1459.0 | 97 | 0.0 | Q4 | retry:7, install:21, wait:24, timeout:9, download:203 |
| 16 | `gainer-predictor` | main | **19.3** | 14.1 | 5291.0 | 374 | 0.0 | Q2 | sleep:27, retry:59, install:54, wait:50, timeout:2, download:567 |
| 17 | `refresh-creator-updates` | main | **18.2** | 15.6 | 125.0 | 8 | 0.0 | Q4 | retry:3, wait:4, timeout:4 |
| 18 | `genome-evolution` | main | **18.1** | 19.0 | 19.0 | 1 | 0.0 | Q4 | retry:1, install:2, timeout:1, download:11 |
| 19 | `taste-profile-scan` | main | **16.6** | 17.0 | 17.0 | 1 | 0.0 | Q4 | retry:2, install:2, wait:2, timeout:4, download:4 |
| 20 | `mercury2-retrain` | main | **15.8** | 16.0 | 16.0 | 1 | 0.0 | Q4 | retry:3, install:2, wait:2, timeout:1, download:111 |
| 21 | `mutation-lab` | fix/cancelled-ops-workflows | **14.5** | 13.6 | 899.0 | 66 | 0.0 | Q4 | retry:10, install:112, wait:200, timeout:3, download:112 |
| 22 | `ueps-pick-runner` | main | **14.4** | 13.0 | 636.0 | 49 | 0.0 | Q4 | sleep:4, retry:8, install:16, wait:16, timeout:12, download:388 |
| 23 | `value_screener_weekly` | main | **12.6** | 13.0 | 13.0 | 1 | 0.0 | Q4 | install:4, wait:2, timeout:3, download:97 |
| 24 | `branch-large-file-dup-guard` | main | **12.4** | 185.2 | 741.0 | 4 | 0.0 | Q4 | retry:3, wait:2, timeout:5, download:1 |
| 25 | `worldclass-pipeline` | fix/gha-scheduled-failures-20261208 | **4.8** | 11.8 | 130.0 | 11 | 0.0 | Q4 | retry:42, install:76, wait:64, download:89 |
| 26 | `dna_strategy_pipeline` | main | **3.2** | 10.4 | 583.0 | 56 | 0.0 | Q4 | retry:24, install:136, wait:144, download:470 |
| 27 | `gha-queue-audit` | main | **1.3** | 12.2 | 647.0 | 53 | 0.0 | Q4 | sleep:4, retry:8, install:8, wait:14, download:44 |

## Review notes

1. **Timeout-less jobs** — any job above 30 min without `timeout-minutes` can occupy a runner indefinitely.
2. **Repeated installs** — `install` counts mean dependency setup runs every job; cache or split.
3. **Sleeps/waits** — `sleep`/`wait` counts are pure cost; they are only acceptable as explicit probes.
4. **Failures on long jobs** — a 74-min job at 27% failure (audit-dashboard) wastes the most minutes.
5. **Split by asset/timeframe** — long scans can be sharded; a split job that fails costs less.
