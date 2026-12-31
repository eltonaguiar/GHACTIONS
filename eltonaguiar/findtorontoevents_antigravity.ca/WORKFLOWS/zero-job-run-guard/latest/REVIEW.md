# Badge batch 144 - zero-job-run-guard

- **Verdict:** GREEN_VERIFIED
- **Run:** [52923419884](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52923419884) (latest completed run from this workflow's OWN runs endpoint, conclusion success, event schedule, branch main, created 2026-12-31T07:26:33Z (2026-12-31 02:26:33 EST), head 502c831f, attempt 1)
- **Reviewed:** 2026-12-31 02:40 EST by hermes-deepseek-flash
- **Method:** run id resolved from the workflow's own runs endpoint (`/actions/workflows/447769281/runs`, workflow file `.github/workflows/zero-job-run-guard.yml`); whole-run log archive fetched once (`GET /actions/runs/52923419884/logs`), ANSI-stripped; every quoted line asserted as a verbatim substring of that raw log; source-echo lines rejected.

## Mechanism

Hourly scan on ubuntu-latest: `tools/check_zero_job_runs.py --self-test` proves the detector can distinguish a zero-job failure from an ordinary one, then the tool scans the last 3 pages of runs on main, looks up jobs for failures, and uploads `zero_job_runs.json` as an artifact.

## Cited runtime evidence (verbatim)

```log
self-test OK: zero-job failure flagged, ordinary failure not, cap honoured
scanned 299 runs; looked up jobs for 40 failures; zero-job runs: 0
Artifact zero-job-runs has been successfully uploaded! Final size is 204 bytes. Artifact ID is 18313320272
```

## Caveat (measured, not assumed)

Scope is main only, 299 of 300 runs (the tool prints its own window). The 204-byte artifact is the sweep's honest empty result - zero zero-job runs found - and the upload is the side effect proving the sweep ran. A green here is only meaningful because the self-test line proves the detector fires.

## What the next run must show

The self-test line stays, and the scan line keeps reporting its run count with `zero-job runs: N` - any N > 0 must come with the offending run ids.
