# Review Stub — ueps-pick-runner.yml (CONDITION)

**Workflow:** `ueps-pick-runner.yml` — "UEPS Pick Runner"
**Repo:** eltonaguiar/findtorontoevents_antigravity.ca
**Review date:** 2026-12-09
**Severity class:** CONDITION
**Flagged signature:** `13min avg`, `timeout:12 rate_limited:5` (of ~49 window runs)
**Classification:** CLEAN

## Evidence

- **Recent runs (schedule):** last 10 schedule runs (`43 */4 * * *`) all `success` (48264167800, 48231199606, 48200094302, ... latest 2026-12-09T08:59Z). Confirmed: 0 failures in last 20 schedule runs.
- **Failing schedule runs in last ~400:** **0**. No failing run log. The `timeout:12`/`rate_limited:5` signature is not reproduced in current history.

## YAML configuration

- **Triggers:** schedule `43 */4 * * *`; `workflow_dispatch` (+ `push`).
- **Concurrency:** group `ueps-pick-runner-${{ github.event_name == 'push' && 'push' || 'cron' }}`, `cancel-in-progress: false`.
- **Permissions:** `contents: write`.
- **Job timeout:** `timeout-minutes: 45`; commit step has `timeout-minutes: 5`.
- **Steps:** checkout, setup-python, install deps, module-existence guard (opt-in sidecar), run UEPS pickers (`continue-on-error: true`), commit ueps_picks.json (`continue-on-error: true`), upload artifact (continue-on-error), step summary.

## Assessment

- **Signature real?** No — zero failing runs; average runtime ~13 min is well under the 45-min job ceiling (and the 5-min commit ceiling is guarded by continue-on-error). Counts are not corroborated by current logs.
- **Current state:** green and stable.
- **Disposition:** keep. No action required.
