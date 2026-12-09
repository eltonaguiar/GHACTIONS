# Workflow fleet review — every active workflow, per-run log read (2026-12-09T13:50Z)

Repo `eltonaguiar/findtorontoevents_antigravity.ca`. Population: **all 434 workflow files**, membership and triggers from a real PyYAML parse of `on:` (a comment that mentions "cron" is not a schedule — that check removed 10 false members from an earlier regex pass).

Scheduled workflows were done first, then the rest: for each workflow, its latest `branch=main` run (`actions/runs`, 1000-run window plus per-workflow fallback), then **that run's log downloaded and read** (`gh run view --log`) and searched for `##[error]` and `Traceback`. A green conclusion alone is not treated as a clean run.

## Counts

- **GREEN**: 349
- **GREEN_WITH_ERRORS**: 9
- **FAILED**: 2
- **CANCELLED**: 0
- **SKIPPED**: 2
- **NO_RUN_ON_MAIN**: 9
- **IN_FLIGHT**: 18
- **DISABLED**: 45
- **workflows with a failure in the 7 h window** (later run green): 9

Total workflows: **434**.

## Failures and defects with the log extract

- `branch-large-file-dup-guard` — FAILED — run 48213939782 @ 2026-12-09T02:32:39Z
  - `?`
- `claude-gainer-tracker` — FAILED — run 48300841128 @ 2026-12-09T12:22:06Z
  - `##[error]Scanner was a NO-OP (reason=no_models); no predictions were produced`
- `ab_analysis` — GREEN but log has an error — run 48277590561 @ 2026-12-09T10:05:59Z
  - `Traceback (most recent call last):`
- `feature-signals-hourly` — GREEN but log has an error — run 48262131434 @ 2026-12-09T08:34:30Z
  - `##[error]All premiumIndex endpoints failed (Binance fapi + Bybit)`
- `genome-daily-pipeline` — GREEN but log has an error — run 48300979674 @ 2026-12-09T12:22:54Z
  - `##[error]FTPError: 530 Login authentication failed`
- `gha-failure-digest` — GREEN but log has an error — run 48305253118 @ 2026-12-09T12:47:25Z
  - `##[error]Process completed with exit code 1.``
- `monthly-calibrator-refit` — GREEN but log has an error — run 48268953966 @ 2026-12-09T09:15:57Z
  - `Traceback (most recent call last):`
- `refresh-top-movies` — GREEN but log has an error — run 48305849815 @ 2026-12-09T12:50:48Z
  - `##[error]Process completed with exit code 1.`
- `validation-gates` — GREEN but log has an error — run 48245607758 @ 2026-12-09T06:40:28Z
  - `Traceback (most recent call last):`
- `worldclass-intelligence` — GREEN but log has an error — run 48292246878 @ 2026-12-09T11:31:30Z
  - `Traceback (most recent call last):`
- `worldclass-pipeline` — GREEN but log has an error — run 48157445404 @ 2026-12-08T20:45:42Z
  - `Traceback (most recent call last):`

## Cron present, no scheduled run on main

- `_dynamic-runner-template` — triggers: workflow_call
- `_schedule-fields` — triggers: workflow_call
- `copilot` — triggers: github-managed
- `db-password-leak-guard` — triggers: pull_request
- `gha-scan-job` — triggers: workflow_call
- `masking-policy-lint` — triggers: pull_request
- `pages-build-deployment` — triggers: github-managed
- `quant-auditor-fast-pr` — triggers: pull_request
- `strategy-performance-no-regression` — triggers: pull_request

## Corrections carried in this version

1. An earlier pass reported 129 workflows as "no log content". That was **my** GitHub API quota exhausting mid-sweep, not empty logs: all 129 re-read at 32–131 KB, and 4 of them carried error lines inside a green run.
2. 117 workflows showed `failure` with zero jobs at 10:44–10:48Z. Those are **branch** runs on `fix/forward-trackers-20261209` from a YAML break fixed by `c947f361`; they are not main runs and are excluded.
3. `hc-parity`, `ml-battleground-retrain`, `dna-mutation-cycle` failed earlier today and their latest run is green — they are counted under "failures in window", not under "failed now", because the page reports the latest run.

## Limits

- One log per workflow (latest main run), not history.
- `NO_RUN_ON_MAIN` includes PR-only gates (`db-password-leak-guard`, `masking-policy-lint`, `quant-auditor-fast-pr`, `strategy-performance-no-regression`) and reusable `workflow_call` templates — they have no main run by design.
- Measurement only: no workflow file in the target repo was modified by this pass.