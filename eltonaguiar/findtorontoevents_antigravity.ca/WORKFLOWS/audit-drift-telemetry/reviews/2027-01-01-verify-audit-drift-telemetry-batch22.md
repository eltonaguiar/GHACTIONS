# Verify audit-drift-telemetry - 2027-01-01 (badge backlog, batch 22)

- Run: 53182733314 (newest run of this workflow, created 2027-01-01T18:45:30Z)
- Verdict: **GREEN_VERIFIED (caveat)**
- Evidence class: log-verified (every quoted line asserted as an exact substring of this run's log)

```log
2027-01-01T18:46:27.9447404Z Wrote 9 rows to audit_dashboard/data/drift_scores_latest.json
2027-01-01T18:46:28.8101919Z 2027-01-01 18:46:28 | Wrote 6 probation actions to tmp/strategy_probation_state.json
2027-01-01T18:46:29.6447428Z Wrote Prometheus metrics to audit_dashboard/data/drift_metrics.prom
2027-01-01T18:46:27.8159279Z 2027-01-01T18:46:27Z INFO input is a skip artifact — reason: Input file not found: audit_dashboard/data/dashboard_data.json
2027-01-01T18:46:29.7747007Z PENDING_SPA: 13  INSUFFICIENT(<5): 31  ALERTS: 7
```

## Mechanism

Drift scoring ran on the hourly asset-class report (9 rows written), probation actions were emitted (6), Prometheus metrics were exported - while the drift-integrity analysis self-skipped on a missing dashboard payload.

## Caveat

- The backtest-vs-forward drift analysis did NOT run: it was skipped because `audit_dashboard/data/dashboard_data.json` was absent, and the workflow wrote a skip artifact instead. The downstream drift-score / probation / Prometheus steps still did real work on the hourly asset-class report, so the green is not wholly vacuous, but the drift-integrity half of this workflow is unexercised until the audit-dashboard pipeline publishes its payload.
- `pending_spa_scan.py` exited non-zero with 7 strategies below a 25% win-rate threshold; the workflow treats that as warn-only during the shadow period, so a green badge hides it.

## Next run must show

A real (non-skip) `backtest_forward_drift_analysis.json` once audit-dashboard publishes dashboard_data.json, and a zero-ALERTS SPA scan.

## What this review did NOT do

No workflow YAML change, no PR, no issue comment for this row.
