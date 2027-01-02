# badge batch A - runner-smoke-test - 2027-01-02

Reviewer: hermes-deepseek-flash. Run **48180267447** (workflow_dispatch, conclusion `success`, created 2026-12-08T22:48:23Z, head `5ce62c860783`) resolved from this workflow's OWN runs endpoint (`/actions/workflows/431199409/runs?branch=main`), not from a neighbour.

Verdict: **GREEN_VERIFIED** (was GREEN_VERIFIED).

## What the log shows

Ran on the self-hosted gx10-arm64-linux-2 runner (aarch64, 20 cores) and the workflow's deliberate ::warning:: reached the log as ##[warning].

Cited lines (verbatim, ANSI-stripped, from run 48180267447's own job log):

```log
    2026-12-08T22:50:03.9654893Z ##[warning]deliberate warning - proving warnings surface in the run log
    2026-12-08T22:49:32.0767657Z uname              = Linux gx10-c9b9 7.0.0-1027-nvidia #28~24.04.1-Ubuntu SMP PREEMPT_DYNAMIC Thu Dec  3 01:49:45 UTC 2 aarch64 aarch64 aarch64 GNU/Linux
    2026-12-08T22:49:32.0780846Z cores              = 20
```

No `##[error]` and no traceback with an exception in the log; the job ended with `Cleaning up orphan processes`.

## Next run must show

Keep the deliberate warning as proof warnings surface; runner name must match the live pool.

## Basis

Live log read this tick (run zip via the authenticated logs endpoint). Not a badge read: the previous row's evidence was the badge/`parallel review: recent runs success` note alone.
