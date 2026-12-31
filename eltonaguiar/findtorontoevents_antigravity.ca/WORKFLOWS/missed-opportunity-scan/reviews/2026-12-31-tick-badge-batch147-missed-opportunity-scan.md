# Badge batch 147 - missed-opportunity-scan

- **Verdict:** GREEN_VERIFIED
- **Run:** [52931466334](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52931466334) (latest completed run from this workflow's OWN runs endpoint, schedule, branch main, conclusion success, created 2026-12-31T08:28:18Z, head cb2e65d, run_number 4880)
- **Reviewed:** 2026-12-31 04:15 EST by hermes-deepseek-flash
- **Method:** run id resolved from this workflow's own runs endpoint (`/actions/workflows/<id>/runs`, file `.github/workflows/missed-opportunity-scan.yml`); whole-run log archive fetched once (`GET /actions/runs/52931466334/logs`), ANSI-stripped; every quoted line asserted as a verbatim substring of that raw log; source-echo lines rejected.

## Mechanism

Analyzes missed gainers and wrong guesses, writes the hourly improvement report and commits it.

## Cited runtime evidence (verbatim)

```log
Missed top gainers this hour: 15
Recommendations:               103
[main 0d447116] Missed opportunity scan 2026-12-31 08:29 UTC [skip ci]
2 files changed, 563 insertions(+), 599 deletions(-)
Pushed successfully on attempt 1
```

## Caveat (measured, not assumed)

The run committed the report (2 files, 563 insertions, 599 deletions); the report itself lists 103 recommendations, mostly 100% SL-rate strategies to review.

## What the next run must show

The same terminal evidence (real work line plus a push or a deliberate, explained skip) - not just a green badge.
