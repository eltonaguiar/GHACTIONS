# Financial workflow audit — 2026-12-09

Per gha-audit Step 5: consumer/value assessment of scheduled finance workflows.
Consumer evidence requires reading feed/artifact references; full tracing is a
follow-up, but the cost/severity ranking below identifies where it matters most.

## Highest-cost finance workflows (minutes / runs / verdict)
| workflow | min | runs | verdict | note |
|---|---|---|---|---|
| copy-trader-intelligence | 6750 | 252 | PROVISIONAL | biggest finance spend; commit-step failures on 619s blobless fetch |
| polymarket-signals | 2768 | 380 | GREEN | 0 wasted; verify page/consumer reads output |
| qa-market-validation | 2177 | 222 | PROVISIONAL | 242 wasted min; push-triggered + schedule |
| copy-trader-forward-test | 1384 | 193 | GREEN | forward-test pipeline |
| crypto-intraday-sim | 957 | 377 | PROVISIONAL | sim ledger; push-contention aborts |
| enhanced-ml-crypto | 893 | 139 | GREEN | ML crypto scoring |
| deploy-findcryptopairs-ftp | 433 | 403 | GREEN | deploy; verify site consumes |
| dashboard-pick-trader | 224 | 192 | SILENT_FAILURE | masked failure; needs log re-check |

## Verdict on consumer evidence
- **Known consumers:** copy-trader-forward-test / copy-trader-intelligence write
  alpha_engine stores consumed by the audit dashboard; crypto-ohlcv-refresh /
  prediction-market-agents feed hub/picks pipelines; deploy-findcryptopairs-ftp
  ships site data. These are justified.
- **Needs explicit consumer proof:** polymarket-signals (2768 min), qa-market-validation,
  crypto-test-portfolios, stock-picks-writer, insider-trades-refresh — confirm a
  data file, page, or downstream job actually reads their artifact before accepting
  the spend as value.
- **Action items:** (1) re-verify dashboard-pick-trader SILENT_FAILURE; (2) prove
  consumers for the five above; (3) if any is consumer-less, disable or drop to
  workflow_dispatch.

* 2026-12-08 23:10:14
