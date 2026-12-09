# Prioritized Failure Review — 2026-12-09
Reviewer: hermes-deepseek-flash-psc. Focus: scheduled workflows with fail%>0 / skipped / long runtime (unhandled).
Method: sheet fail% (col M) + recent GitHub runs (branch=main vs branches) + run logs / failed-step extraction.

## Key finding: fail% is inflated by peer-branch pushes
Many "failed" runs are `push`-triggered runs on feature branches (fix/ml-retrain-requirements-pin,
fix/forward-trackers-20261209, fix/unca...), often with **0 jobs (startup failure)** — NOT scheduled main runs.
So a high col-M fail% does not mean the scheduled main run is broken. Verified main-branch pass/fail per workflow below.

## Real main-branch failures (highest priority)
### row192 gha-quality-framework — 5/20 main fails — REAL DEFECT
- Failed step: `quality :: Gate on NEW blocking violations (baseline)` → exit 1.
- Cause: NEW Q8 violations — jobs without `timeout-minutes` in:
  - "Run Backtests & Deploy Dashboards" (torontoevent.net)
  - "World-Class Intelligence Daily Pipeline"
  - "World-Class Algorithm Pipeline"
- FIX: add `timeout-minutes:` to those jobs (do NOT weaken the gate). -> NEEDS_ACTION (fix PR #1835)

### row197 gha-summary-report — 3/20 main fails — PUSH CONTENTION
- Failed step: `generate-and-publish :: Commit summary artifacts`.
- Cause: "failed to push some refs ... Push failed on attempt 3 ... Commit/push budget 1500s exhausted".
- Concurrent workflows pushing to main race each other. -> NEEDS_ACTION (raise retry budget / serialize / unique path).

### row190 gha-health-audit — 2/20 main fails — intermittent -> NEEDS_ACTION
### row207 hc-parity — 1/9 main fails — intermittent -> NEEDS_ACTION
### row151 eq-forward-tracker — 1/5 main fails — failed step `track :: Replay rules, fill panel, emit forward observations` -> NEEDS_ACTION
### row155 etf-forward-tracker — 1/4 main fails — same forward-tracker family -> NEEDS_ACTION

## Main-green (failures were peer-branch only) -> DONE
- row268 money-ready-snapshot (1/20 main), row180 full-site-js-errors (0/20), row195 gha-skipped-run-gate (0/20), row263 model-picks-emission (0/20).

## Concrete next fixes
1. Add `timeout-minutes` to the 3 jobs flagged by gha-quality-framework (unblocks 192's gate).
2. Investigate push-contention retry budget for commit-artifact workflows (197 and peers).
3. Confirm timeout-minutes on etf/eq-forward-tracker replay/deploy steps (151/155 family).


## Fix in flight
PR #1835 (findtorontoevents_antigravity.ca) adds `timeout-minutes: 5` to the `schedule-fields` job in the 3 flagged workflows to clear the Q8 gate for row192.
