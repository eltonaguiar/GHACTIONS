# Review stub — test-portfolios.yml

**Status:** SUSPECT — reviewed. **Verdict:** Hourly schedule green again; Dec 5 failures were a transient git-auth outage. Recovered.

## YAML facts
- Triggers: `schedule` `16 * * * *` (hourly, staggered), `workflow_dispatch`.
- Job `run`: `ubuntu-latest` (or `vars.ACTIONS_RUNNER_LABEL`), `timeout-minutes: 10`, Python 3.10. Permissions: `contents: write`.
- Concurrency: group `test-portfolios`, `cancel-in-progress: false` (pending-run replacement accepted in comment). Cache: none. `continue-on-error`: 0.

## Evidence
- Last 10 schedule runs on `main` all `success`: 48270888676 (2026-12-09T09:27:21Z), 48261342290, 48252021301, 48245163528, 48235996424, 48228629867, 48221220372, 48212908837, 48204008386, 48198062565.
- Latest job 148188172500: success, `##[error]` count 0, `Pushed successfully on attempt 1`.
- Latest failing schedule run: 47503775207 (2026-12-05T09:20:50Z), job 145623383314 `run` failure — part of a same-morning cluster (47493568553, 47498783741, 47503775207). Quoted:
  - `##[error]fatal: could not read Username for 'https://github.com': terminal prompts disabled`
  - `The process '/usr/bin/git' failed with exit code 128`
- One later schedule cancel, 48175331061 (2026-12-08T22:20:39Z), sits between hourly successes.
- Ignored: push failure 48266298936 (2026-12-09T09:00:22Z) on `fix/ml-retrain-requirements-pin` — known 0-job conflict-marker phantom.

## Root cause / recovered
- Dec 5 cluster: commit/push step lost GitHub credentials (exit 128), not the tracker script and not a timeout. Hourly successes resumed and continue through 2026-12-09.

## Disposition
- SUSPECT → recovered. No action.
