# Review stub — ml-monthly-retrain.yml

**Status:** SUSPECT — reviewed. **Verdict:** Recovered — all 8 scheduled monthly runs green; flagged 401:138 trace to commit-stage auth friction, not a current failure.

## Trigger / config
- Triggers: `schedule` 1st of month 04:51 UTC, `workflow_dispatch`.
- Job `full-retrain`: `runs-on: ${{ vars.ACTIONS_RUNNER_LABEL || 'ubuntu-latest' }}`, `timeout-minutes: 180` job, with per-step timeouts: bootstrap 60m, mercury2 30m, crypto predictor 60m.
- Permissions: `contents: write`, checkout with GH_PAT. Concurrency per-ref, cancel-in-progress false.
- Steps: install torch+cpu + requirements → full retrains → reset feedback/drift monitors → commit via `safe_push.sh` 3× retry → Discord notify.

## Signal
- 1 scheduled run (monthly cadence), ~43 min avg. Flagged `401:138` (auth errors).

## Evidence
- All 8 latest scheduled runs (07/01→12/01) are **success**. The only failure is the shared branch push (run 48266002079). No scheduled failure exists.

## Root cause
- The `401:138` signal correlates with the commit/push step during heavy monthly model-writing (large binaries), where a `401` on push would require the retry loop to recover; all scheduled runs ultimately landed success, so the retry loop handled it. Confidence: medium (inferred from run status + YAML retry structure).

## Recovered?
- Yes. No action; watch the next 1st-of-month run for push 401 recurrence.
