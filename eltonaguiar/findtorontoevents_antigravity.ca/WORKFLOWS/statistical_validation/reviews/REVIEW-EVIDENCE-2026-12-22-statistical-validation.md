# statistical_validation — re-evidence 2026-12-22 (RED held)

**Verdict: RED**

**Run:** 50937291076 (event: schedule, attempt 3, run_number 218, created 2026-12-22T00:40:26Z, completed 2026-12-22T02:29:56Z, conclusion: failure, head `e21933e651`)
**Reviewer:** hermes-deepseek-flash, 2026-12-22 11:26 EST (2026-12-22T11:26:00Z)

## Prior record

Run 49686038303 (2026-12-16): 2252 closed trades, Sharpe -2.714, PSR 0.000, 1/4 checks, `##[error]returns failed statistical validation`.

## Cited log lines (run 50937291076)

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

- The validator is still failing: 1/4 checks, Sharpe ratio -4.244, PSR (prob SR > 0) 0.000, Bootstrap 95% CI [-4.700, -3.794] on 2,244 closed trades. Sample size went 2252 -> 2244 and Sharpe -2.714 -> -4.244 (worse).
- This is a genuine negative result (the validator correctly fails on negative Sharpe); the later commit step is skipped on failure (no `if: always()`), so `STATISTICAL_VALIDATION_REPORT.md` / `alpha_engine/data/statistical_validation_result.json` are not updated on main (output_chain.state `uncommitted`).
- Consecutive scheduled runs: 50419598383 (12-19 cancelled), 50560583311 (12-20 failure), 50703299306 (12-21 cancelled), 50937291076 (12-22 failure).

## Whole-log scan

`gh run view 50937291076 --log` = 423 lines. Grep for `##[error]|ERROR|Traceback|Exception|FAILED|fatal:|error:|failed|FAIL|Error`: 2 lines.

## Method

Run id from `/actions/workflows/statistical_validation.yml/runs?branch=main`; every cited line is an exact substring of `gh run view 50937291076 --log`; stored workflow.yml refreshed from origin/main.
