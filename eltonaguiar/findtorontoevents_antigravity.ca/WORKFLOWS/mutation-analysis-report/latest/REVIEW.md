# Badge batch 143 - mutation-analysis-report

- **Verdict:** GREEN_VERIFIED
- **Run:** [52240342515](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52240342515) (latest from this workflow's OWN runs endpoint, conclusion success, event schedule, branch main, created 2026-12-28T06:33:18Z (2026-12-28T01:33:18Z UTC), head bd6ef819, attempt 1)
- **Reviewed:** 2026-12-31 02:01 EST by hermes-deepseek-flash
- **Method:** run id resolved from the workflow's own runs endpoint (`/actions/workflows/282205700/runs?branch=main`, workflow file `.github/workflows/mutation-analysis-report.yml`); whole-run log archive fetched once (`GET /actions/runs/52240342515/logs`), ANSI-stripped; every quoted line asserted as a verbatim substring of that raw log; source-echo lines rejected.

## Mechanism

Weekly mutation-compatibility report: runs the mutation analysis over `alpha_engine/data/closed_picks.json`, writes `mutation_artifacts/full_report.txt`, the compatibility matrix and the week-over-week decay file, caches the matrix, then uploads the artifacts.

## Cited runtime evidence (verbatim)

```log
With the provided path, there will be 4 files uploaded
Artifact mutation-analysis-bd6ef819101adc66e2336c0167c9755e07ec3665 has been successfully uploaded! Final size is 1886 bytes. Artifact ID is 18028575083
```

## Caveat (measured, not assumed)

Weekly cadence (Mondays), so the 2026-12-28 run is current. The artifact is small (1886 B, 4 files) but it is a real uploaded artifact; the matrix cache was saved under a run-id key (`mutation-compat-52240342515`), so it can never hit on a later run.

## What the next run must show

Next Monday's run uploads a finalized artifact with a new artifact id and a non-empty matrix CSV.
