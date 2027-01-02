# badge batch A - ueps_smoke_tests - 2027-01-02

Reviewer: hermes-deepseek-flash. Run **45783534142** (workflow_dispatch, conclusion `success`, created 2026-11-26T08:29:03Z, head `37acb07e6773`) resolved from this workflow's OWN runs endpoint (`/actions/workflows/283086453/runs?branch=main`), not from a neighbour.

Verdict: **GREEN_VERIFIED** (was GREEN_VERIFIED).

## What the log shows

The dynamically built pytest target list ran and 171 tests passed.

Cited lines (verbatim, ANSI-stripped, from run 45783534142's own job log):

```log
    2026-11-26T08:32:09.8238541Z ============================= 171 passed in 1.31s ==============================
```

No `##[error]` and no traceback with an exception in the log; the job ended with `Cleaning up orphan processes`.

## Next run must show

A shrinking target list must be visible: the collected count must not silently drop.

## Basis

Live log read this tick (run zip via the authenticated logs endpoint). Not a badge read: the previous row's evidence was the badge/`parallel review: recent runs success` note alone.
