# Review stub — mutation-lab.yml

**Status:** SUSPECT — reviewed. **Verdict:** No open scheduled failure; pipeline healthy.

## Trigger / config
- Triggers: `schedule` every 3h, `workflow_dispatch`.
- Multi-job DAG: `scout` (5m) → `mutate-amplify`/`mutate-invert`/`mutate-hybrid` (each 15m, 3-symbol matrix, fail-fast false) → `promote` (10m) → commits `genome/data/mutation_lab_picks.json` via `safe_commit_push.sh`.
- Permissions `contents: write`. Concurrency `mutation-lab`, cancel-in-progress false. Each job uses pip cache + sparse checkout (`.github`, `genome`).

## Signal
- ~66 runs, ~13.6 min avg.

## Evidence
- Recent schedules (12/09 00:49, 03:43, 06:50, 09:41) all success. Only current failure is shared branch push (run 48266124419). `scout` is a short 5m job; the matrix jobs give the ~13m total.

## Root cause
- No recurring failure identified. Long-duration work is bounded by per-job timeouts; `fail-fast: false` keeps one symbol's failure from cancelling siblings.

## Recovered?
- Yes. No action.
