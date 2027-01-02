# badge batch A - hypothesis-registry-guard - 2027-01-02

Reviewer: hermes-deepseek-flash. Run **51561018317** (push, conclusion `success`, created 2026-12-24T10:00:27Z, head `c880e75adc77`) resolved from this workflow's OWN runs endpoint (`/actions/workflows/440970322/runs?branch=main`), not from a neighbour.

Verdict: **GREEN_VERIFIED** (was GREEN_VERIFIED).

## What the log shows

Both halves executed: the ids test passed and the append-only check compared 236 registered ids before vs after with none removed.

Cited lines (verbatim, ANSI-stripped, from run 51561018317's own job log):

```log
    2026-12-24T10:01:18.6249370Z 4 passed in 0.51s
    2026-12-24T10:01:19.3827698Z append-only: 236 registered id(s) before, 236 after, none removed - OK
```

No `##[error]` and no traceback with an exception in the log; the job ended with `Cleaning up orphan processes`.

## Next run must show

The append-only line must keep printing before/after counts; a removal must fail the job.

## Basis

Live log read this tick (run zip via the authenticated logs endpoint). Not a badge read: the previous row's evidence was the badge/`parallel review: recent runs success` note alone.
