# Badge batch 145 - monthly-calibrator-refit

- **Verdict:** RED
- **Run:** [51676051230](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/51676051230) (latest completed run from this workflow's OWN runs endpoint, conclusion failure, event push on branch fix/worktree-rm-guard, created 2026-12-24T22:11:15Z (2026-12-24 17:11:15 EST), head eea0ecd2, attempt 1 - ZERO jobs)
- **Reviewed:** 2026-12-31 03:10 EST by hermes-deepseek-flash
- **Method:** run id resolved from the workflow's own runs endpoint (`/actions/workflows/282205698/runs`, workflow file `.github/workflows/monthly-calibrator-refit.yml`); `GET /actions/runs/51676051230/logs` answered **404 Not Found** (the run has zero jobs, so no log exists); the quoted lines below are from run 48268953966 (the last run that executed a job), fetched the same way, ANSI-stripped, and asserted as verbatim substrings of that raw log - they are NOT evidence for the verdict run; source-echo lines rejected.

## Mechanism

Monthly (M-060) refit of the confidence calibrators: `python -m alpha_engine.confidence_calibrator fit`, then writes `alpha_engine/data/confidence_calibrators.json` and `reports/calibrator_refit_<month>.md`, and commits via `.github/scripts/safe_commit_push.sh`.

## Cited runtime evidence (verbatim)

```log
Fitted calibrators written to /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/alpha_engine/data/confidence_calibrators.json
[main 31dfb8b2] chore(M-060): monthly confidence calibrator refit 2026-12 [skip ci]
```

## Caveat (measured, not assumed)

NO runtime log exists for the verdict run: the jobs endpoint returns an empty list and created_at == updated_at (a zero-job run), and `GET /actions/runs/51676051230/logs` answers 404 Not Found. The RED verdict therefore rests on the runs endpoint (conclusion failure) plus the empty jobs list, not on a log line - recorded explicitly as endpoint-evidenced. The quoted lines above come from the last run that did execute a job, 48268953966 (workflow_dispatch, 2026-12-09, success), and are labelled as such, not as evidence for the verdict run. The zero-job failure happened on a push to a fix branch; whether the monthly cron is affected is unknown.

## What the next run must show

A scheduled run with at least one job and a fetchable log; if the zero-job condition repeats it is a trigger/workflow-definition defect and should be filed.
