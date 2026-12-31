# Badge batch 145 - master-automation-scheduler

- **Verdict:** SILENT_FAILURE
- **Run:** [52922152202](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52922152202) (latest completed run from this workflow's OWN runs endpoint, conclusion success, event schedule, branch main, created 2026-12-31T07:16:46Z (2026-12-31 02:16:46 EST), head ac2369df, attempt 1)
- **Reviewed:** 2026-12-31 03:20 EST by hermes-deepseek-flash
- **Method:** run id resolved from the workflow's own runs endpoint (`/actions/workflows/281985455/runs`, workflow file `.github/workflows/master-automation-scheduler.yml`); whole-run log archive fetched once (`GET /actions/runs/52922152202/logs`), ANSI-stripped; every quoted line asserted as a verbatim substring of that raw log; source-echo lines rejected.

## Mechanism

Hourly `hourly-tasks` job: polls all registered systems with ML enhancement, applies signal-quality filtering, checks ML model status, then commits and pushes the generated updates. Picks are delivered by `picks_router` to channels (master_picks, freshpicks, incubator, sandbox) through webhooks.

## Cited runtime evidence (verbatim)

```log
Active systems: 4
Consensus signals: 53
WARNING:picks_router:No webhook configured for channel: incubator
WARNING:picks_router:No webhook configured for channel: sandbox
INFO:picks_router:Batch send complete: {'master_picks': 0, 'freshpicks': 0, 'incubator': 0, 'sandbox': 0, 'failed': 56}
Signals routed: {'master_picks': 0, 'freshpicks': 0, 'incubator': 0, 'sandbox': 0, 'failed': 56}
Pushed successfully on attempt 1
```

## Caveat (measured, not assumed)

The badge is green and the data commit pushed, but 53 consensus signals produced 0 deliveries and 56 failed sends. The job exit status does not reflect delivery failure, which is the silent-failure defect: the workflow's purpose (routing picks) failed entirely while reporting success. The missing webhooks for incubator/sandbox may be intentional, but master_picks and freshpicks are also 0, so no channel received anything. Not fixed here; it needs an owner decision (configure webhooks, or make the step fail loudly).

## What the next run must show

A nonzero delivered count in `Signals routed`, or an explicit red failure - not `failed: 56` under a green badge.
