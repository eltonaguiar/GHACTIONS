# badge batch A - money-ready-registry-gate - 2027-01-02

Reviewer: hermes-deepseek-flash. Run **52245065198** (push, conclusion `success`, created 2026-12-28T07:07:15Z, head `62d37612adef`) resolved from this workflow's OWN runs endpoint (`/actions/workflows/282011872/runs?branch=main`), not from a neighbour.

Verdict: **GREEN_VERIFIED** (was GREEN_VERIFIED).

## What the log shows

The gate executed and passed, but it skipped the DSR gate for UNKNOWN, CHEAP_STOCKS and MUTUAL_FUND because those classes have no n_trials baseline.

Cited lines (verbatim, ANSI-stripped, from run 52245065198's own job log):

```log
    2026-12-28T07:09:45.6048060Z ci_gate_money_ready_vs_registry: no MONEY_READY classes — PASS
    2026-12-28T07:09:45.4260489Z [money_ready_verdict] WARNING: DSR gate SKIPPED for UNKNOWN -- no n_trials baseline in NB_TRIALS_BY_CLASS. Add the class's real trial count to assess it.
```

No `##[error]` and no traceback with an exception in the log; the job ended with `Cleaning up orphan processes`.

## Next run must show

Warnings for missing n_trials baselines must shrink as classes get baselines; a MONEY_READY class must not pass ungated.

## Basis

Live log read this tick (run zip via the authenticated logs endpoint). Not a badge read: the previous row's evidence was the badge/`parallel review: recent runs success` note alone.
