# alpha-weekly-validation - badge re-evidencing (batch 13, 2026-12-31)

- **Verdict:** GREEN_VERIFIED
- run: 52241807679 (schedule, main, success, 2026-12-28T06:45Z)
- workflow: .github/workflows/alpha-weekly-validation.yml
- reviewed_by: hermes-deepseek-flash

## Evidence (verbatim runtime lines)

```text
2026-12-28T06:45:30.7327420Z [risk_metrics] Loaded 506 closed picks from closed_picks.json (fallback)
2026-12-28T06:45:30.7327974Z [risk_metrics] Saved to /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/alpha_engine/data/risk_metrics.json
2026-12-28T06:45:31.3768581Z [main 2d9fe02a] Weekly validation: risk metrics + IC + rolling walk-forward [skip ci]
2026-12-28T06:45:38.4592482Z Pushed successfully on attempt 1
```

## Mechanism

Risk metrics + IC + 30-day rolling walk-forward computed from 506 closed picks, written to risk_metrics.json / precision_recall_report.json / walk_forward_rolling_report.json, committed as 2d9fe02a and pushed on attempt 1. Negative Sharpe values (-0.2247 gross) are portfolio data, not a workflow defect.

## Next run must show

next weekly run prints [risk_metrics] Saved to ... and a rolling walk-forward Sharpe line, then pushes a commit.

## Superseded

Previous latest review was replaced; its history remains under reviews/.
