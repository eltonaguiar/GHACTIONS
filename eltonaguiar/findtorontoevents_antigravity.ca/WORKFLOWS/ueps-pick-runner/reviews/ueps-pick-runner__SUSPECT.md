# Review stub — ueps-pick-runner.yml

**Status:** SUSPECT — reviewed. **Verdict:** Recovered — timeout history mitigated; current schedules green.

## Trigger / config
- Triggers: `schedule` every 4h (cron `43 */4 * * *`), `workflow_dispatch`.
- Job `run-ueps-pickers`: `runs-on: var.ACTIONS_RUNNER_LABEL || ubuntu-latest`, `timeout-minutes: 45`. Checkout `fetch-depth: 0` + `filter: blob:none`, GH_PAT.
- Permissions: `contents: write`. Concurrency group `ueps-pick-runner-${{ … }}` (dead `push` expression, pinned to literal), cancel-in-progress false.
- Key steps: install pandas/pyarrow/yfinance + requirements → module-existence guard → run pickers with `continue-on-error: true` → commit `ueps_picks.json` (`continue-on-error: true`, 5m cap, 3× safe_push retry) → upload artifact → step summary.

## Signal
- ~49 runs, ~13 min avg. Flagged `timeout:12`.

## Evidence
- Recent schedules (12/08–12/09) all success. Only current failure is shared branch push (run 48266481248).

## Root cause
- Historical timeouts hit the commit step during main storms; the 5m step cap + retry loop + continue-on-error handle it. The pickers step is fail-open by design (`continue-on-error`), so a picker crash does not fail the workflow — it degrades to no-data rather than a red run.

## Recovered?
- Yes. No action.
