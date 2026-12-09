# Review stub — walkforward-gate.yml

**Status:** SUSPECT — reviewed. **Verdict:** Mostly recovered; rate-limit/timeout history addressed by design; no open scheduled failure.

## Trigger / config
- Triggers: `pull_request` (main, paths `alpha_engine/**`,`incubator/**`,`tools/check_walkforward_gate.py`,tests), `push` (main, data paths), `workflow_dispatch` (threshold input).
- Job `gate`: `ubuntu-latest`, `timeout-minutes: 30`, checkout `fetch-depth: 0` + `filter: blob:none` (diff-aware).
- Gate is **blocking on PR**; **informational on push/cron** (`continue-on-error: true` on the push/cron variant).
- Concurrency: `${{ github.workflow }}-${{ github.ref }}`, cancel-in-progress true. No pip cache.

## Signal
- Flagged `timeout:54` and `rate_limited:19` across run history.

## Evidence
- Recent runs (12/09): all PRs green. Sole failure is `head=fix/ml-retrain-requirements-pin` (push, run 48265916863, display title "Pin scikit-learn <2 for ml-battleground-retrain on Python 3.12") — the shared branch failure, not a gate logic issue.
- Historical `timeout:54` accounted for by the 30-min job timeout being hit while `git diff` / run-on large trees or PR storms; that is buffered by `cancel-in-progress` and non-blocking push/cron path.

## Root cause
- The `timeout`/`rate_limited` signals correlate with hot PR periods and the gate depending on `origin/${{ github.base_ref }}` full-history diff (slow against big trees). It does not leave production exposed because push/cron runs are `continue-on-error`.

## Recovered?
- Yes on main. Non-actionable. If PR-blocking gate timeouts recur, consider raising `fetch-depth`/filter strategy; not urgent.
