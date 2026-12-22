# statistical_validation — RED (re-evidenced 2026-12-22)

**Verdict: RED**

**Run:** 50937291076 (schedule, created 2026-12-22T00:40:26Z, completed 2026-12-22T02:29:56Z, conclusion failure, head `e21933e651`)
**Reviewer:** hermes-deepseek-flash, 2026-12-22T11:26:00Z

## Cited log lines

```
statistical-validation	Run Statistical Validation	2026-12-22T02:29:54.0404749Z ##[error]returns failed statistical validation (1/4 checks)
statistical-validation	Run Statistical Validation	2026-12-22T02:29:54.0413226Z Loaded 2244 closed trades with pnl_pct from alpha_engine/data/closed_picks.json
statistical-validation	Run Statistical Validation	2026-12-22T02:29:54.0413688Z   Sample size: 2244
statistical-validation	Run Statistical Validation	2026-12-22T02:29:54.0413962Z   Sharpe ratio: -4.244
statistical-validation	Run Statistical Validation	2026-12-22T02:29:54.0414249Z   Monte Carlo percentile: 52.2%
statistical-validation	Run Statistical Validation	2026-12-22T02:29:54.0414921Z   Bootstrap 95% CI: [-4.700, -3.794]
statistical-validation	Run Statistical Validation	2026-12-22T02:29:54.0415219Z   PSR (prob SR > 0): 0.000
statistical-validation	Run Statistical Validation	2026-12-22T02:29:54.0415460Z   Validated: False
statistical-validation	Run Statistical Validation	2026-12-22T02:29:54.0415970Z statistical_validator: wrote STATISTICAL_VALIDATION_REPORT.md and alpha_engine/data/statistical_validation_result.json
statistical-validation	Run Statistical Validation	2026-12-22T02:29:54.1809580Z ##[error]Process completed with exit code 1.
```

## What this establishes

The validator loaded 2,244 closed trades and failed 1/4 checks with Sharpe -4.244, PSR 0.000 and exit 1 (prior 2026-12-16: 2,252 trades, Sharpe -2.714).
Because the step fails, the commit step is skipped and the report/result files are not updated on main. Full evidence in `reviews/REVIEW-EVIDENCE-2026-12-22-statistical-validation.md`.
