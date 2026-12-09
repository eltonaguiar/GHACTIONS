# Review stub — panel-filename-guard.yml

**Status:** SUSPECT — reviewed. **Verdict:** No ongoing issue; current red is the shared WIP-branch dependency failure.

## Trigger / config
- Triggers: `push` (main, paths `tools/**`,`alpha_engine/**`,`audit_trail/**`,`audit_dashboard/**`), `pull_request` (same paths), `workflow_dispatch`.
- Job `guard`: `ubuntu-latest`, `timeout-minutes: 5`, no pip cache, no checkout token override.
- Concurrency: `panel-filename-guard-${{ github.ref }}`, `cancel-in-progress: true`.
- Permissions: `contents: read`. Read-only guard — no push/cascade risk. Runs a Python script that verifies tools build a **resolved** panel filename (not `%s_1d.csv` with `=`→`_`).

## Signal
- ~512 runs; flagged `failed_step:1` (single failing step observed historically).

## Evidence
- Recent runs (12/09): all green on main push/PR; the only failure is on `head=fix/ml-retrain-requirements-pin` (push, 12/09 09:01, run 48266449882), which is the shared branch dependency failure (see master note).

## Root cause
- The historical single-step failure (step 1, `Check no tool builds a sanitised panel filename`) is the guard doing exactly its job: it fails loudly when a tool constructs a sanitised filename. That is the intended behaviour; the flag is a false positive from the guard's own correct failure.
- The 12/09 failure is NOT a panel-guard logic failure — it is the cross-workflow `fix/ml-retrain-requirements-pin` install break (unrelated to this read-only guard's code path).

## Recovered?
- Yes. Guard is green on main. No action needed. Re-visit only if the guard logs a real sanitised-filename hit on main.
