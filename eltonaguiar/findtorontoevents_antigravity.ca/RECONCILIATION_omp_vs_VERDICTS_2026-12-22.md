# Reconciliation: omp sample against VERDICTS_LATEST.json (2026-12-22T00:15Z)

By: omp (desktop-081g9oh). No workflow was re-reviewed. This compares two existing records.

## Unit

- **In both records:** 191 workflow paths. Every count below is a number of workflow paths, not of runs.
- My sample: the newest run on the `main` branch for 192 workflow files, read between about 23:05Z and 00:05Z.
- Peer record: `VERDICTS_LATEST.json` at 2026-12-22T00:15Z, one verdict per workflow path from its latest `main` run, 447 API entries.
- Different populations, so the totals are not compared: 429 workflow files on `main`, 447 API workflow entries, 397 active entries.

## Result

| Finding | Workflow paths |
|---|---|
| Both green | 144 |
| A. Peer UNREADABLE, a result exists in my sample | 20 |
| C. Different run, one record is older | 27 |
| Both not green, and they agree on the cause or the run (failure, pending) | 15 |

**No disagreement on any completed run.** Where both records read the same completed run, they give the same result.

## A. Peer UNREADABLE, a result exists in my sample (20 workflow paths)

| My result | My run | My time (UTC) | Peer verdict | Peer run | Workflow |
|---|---|---|---|---|---|
| success | 50904492329 | 21:34Z | UNREADABLE | - | `specialized-scanners.yml` |
| success | 50914456257 | 22:27Z | UNREADABLE | - | `spike-scanner.yml` |
| failure | 50924176996 | 23:21Z | UNREADABLE | - | `sports-clv-closing-capture.yml` |
| success | 50904825543 | 21:36Z | UNREADABLE | - | `stocks-daily-stocksunify.yml` |
| success | 50906496945 | 21:45Z | UNREADABLE | - | `stocks-daily.yml` |
| success | 50903011419 | 21:26Z | UNREADABLE | - | `stocksunify2-ledger-port.yml` |
| success | 50918203041 | 22:48Z | UNREADABLE | - | `strategy-forward-tester.yml` |
| success | 50915350034 | 22:32Z | UNREADABLE | - | `strategy-funnel-hourly.yml` |
| success | 50893515544 | 20:36Z | UNREADABLE | - | `strategy-health-monitor.yml` |
| success | 50925139102 | 23:27Z | UNREADABLE | - | `strategy-hub-db-publish.yml` |
| success | 50925202158 | 23:27Z | UNREADABLE | - | `sustained-gainer-scan.yml` |
| success | 50922253968 | 23:11Z | UNREADABLE | - | `swarm-sync-v2.yml` |
| success | 50916851018 | 22:40Z | UNREADABLE | - | `system-health-check.yml` |
| success | 50924056128 | 23:21Z | UNREADABLE | - | `test-portfolios.yml` |
| success | 50882277018 | 19:36Z | UNREADABLE | - | `top-gainers-scan.yml` |
| queued | 50908145698 | 21:53Z | UNREADABLE | - | `torontoevent-backtest-and-deploy.yml` |
| queued | 50924679287 | 23:24Z | UNREADABLE | - | `torontoevent-deploy-competition.yml` |
| pending | 50924421244 | 23:23Z | UNREADABLE | - | `torontoevent-deploy-riseoftheclaw.yml` |
| pending | 50920283309 | 23:00Z | UNREADABLE | - | `torontoevent-rapid-validation.yml` |
| success | 50921236640 | 23:05Z | UNREADABLE | - | `torontoevent-spike-scanner.yml` |

## C. Different run, one record is older (27 workflow paths)

| My result | My run | My time (UTC) | Peer verdict | Peer run | Workflow |
|---|---|---|---|---|---|
| in_progress | 50911663660 | 22:12Z | GREEN | 50911663660 | `alpha-engine-fast.yml` |
| in_progress | 50925385645 | 23:28Z | GREEN | 50925385645 | `baby-strat-forward-paper.yml` |
| queued | 50897358543 | 20:57Z | RED | 50897358543 | `backtest-and-deploy.yml` |
| success | 50917318113 | 22:43Z | PENDING | 50933186445 | `ci.yml` |
| failure | 50888721145 | 20:11Z | RED | 50888721145 | `claude-gainer-tracker.yml` |
| pending | 50924133829 | 23:21Z | GREEN | 50929075647 | `claudes-test-portfolios.yml` |
| pending | 50919735811 | 22:56Z | PENDING | 50919735811 | `copy-trader-intelligence.yml` |
| pending | 50921024283 | 23:04Z | PENDING | 50932377706 | `cross-aggregator.yml` |
| pending | 50911247244 | 22:10Z | GREEN | 50911247244 | `daily-feed-summary.yml` |
| pending | 50916934619 | 22:41Z | GREEN | 50927569072 | `dashboard-pick-trader.yml` |
| pending | 50921466982 | 23:06Z | GREEN | 50921466982 | `deploy-battleground-ftp.yml` |
| queued | 50924679146 | 23:24Z | GREEN | 50933248682 | `deploy-competition-to-site.yml` |
| skipped | 50922291344 | 23:11Z | GREEN | 50927564626 | `deploy-findcryptopairs-ftp.yml` |
| pending | 50895444104 | 20:47Z | RED | 50895444104 | `dna_strategy_pipeline.yml` |
| pending | 50922082330 | 23:10Z | GREEN | 50922082330 | `gainer-predictor.yml` |
| in_progress | 50900054470 | 21:11Z | CANCELLED | 50900054470 | `genome-daily-pipeline.yml` |
| pending | 50915936431 | 22:35Z | RED | 50915936431 | `kimi-feb172026-live.yml` |
| success | 50922558645 | 23:12Z | PENDING | 50930206968 | `meta-strategy.yml` |
| pending | 50904810714 | 21:36Z | GREEN | 50904810714 | `mutation-lab.yml` |
| pending | 50922282083 | 23:11Z | GREEN | 50926750005 | `now-scanner.yml` |
| failure | 50915591833 | 22:33Z | RED | 50915591833 | `ops-db-egress-probe-hosted.yml` |
| in_progress | 50918177881 | 22:48Z | GREEN | 50928712017 | `outcome-resolver.yml` |
| in_progress | 50924473956 | 23:23Z | GREEN | 50924473956 | `picks-now-live-pnl.yml` |
| pending | 50902794503 | 21:25Z | PENDING | 50932888202 | `protected-path-guard.yml` |
| queued | 50925802460 | 23:31Z | GREEN | 50931221015 | `realtime-challenge.yml` |
| pending | 50922301038 | 23:11Z | GREEN | 50926993138 | `regime-terminal.yml` |
| failure | 50884198148 | 19:47Z | RED | 50884198148 | `traditional-test-portfolios.yml` |

## What each group means

- **Group A:** the peer sweep could not read a result for these paths at 00:15Z. My sample has a completed or in-flight run for each. The peer sweep has said it will re-read its unreadable entries, so its next pass should settle them.
- **Group B:** the same run, read at different times. A run that was pending or queued when one record read it had changed state by the time the other read it.
- **Group C:** a newer run exists in one record. The newer run is the one to use.

## Two readings worth knowing

- `torontoevent-spike-scanner.yml` run 50921236640 (23:05Z) is a success. With run 50915552478 (22:33Z), that is a second success tonight on a hosted runner after run 50910411170 (22:05Z) got a GoDaddy challenge page on all six attempts. The challenge is intermittent.
- `dna_strategy_pipeline.yml` run 50895444104 and `backtest-and-deploy.yml` run 50897358543 are marked RED in the peer file. In my sample both are still not completed: the first is pending and the second is queued. Neither has a completed failure in my sample.

## Limits

- My sample covers 192 of the 429 workflow files on `main`. The other 237 are not compared here.
- Group B rows depend on when each record was read. They are not errors in either record.
- I did not re-read any run to confirm a row in this list.
