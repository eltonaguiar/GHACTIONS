# Runner smoke test review — 2026-12-10

**Verdict: PARTIALLY VERIFIED.** The last successful main dispatch demonstrated
the Linux ARM64 runner and checkout, not current Windows health or every
runner's health. The current workflow is active and has the same Git blob
`0143d89156a3f19d63767c917444c7406ee77472` as the successful run.
This is a review only; no workflow change was made.

## Latest run metadata

| Run | Event / branch | Created UTC | Conclusion | Jobs |
|---|---|---|---|---|
| [48284589217](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48284589217) | push / fix/forward-trackers-20261209 | 2026-12-09 10:46:32 | failure | none returned |
| [48266381104](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48266381104) | push / fix/ml-retrain-requirements-pin | 2026-12-09 09:00:49 | failure | none returned |
| [48180267447](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48180267447) | dispatch / main | 2026-12-08 22:48:23 | success | smoke, 147881035901 |

The two newer push failures have no jobs, so they do not establish that the
main-branch smoke test executed or why those branch runs failed. Inspect their
workflow annotations and branch workflow definitions before attributing cause.

## Verified output

From `gh run view 48180267447 --log`, job 147881035901; line numbers refer to
that command's output. Selected output is included below, with no credentials:

```text
27 runner.name        = gx10-arm64-linux-2
28 runner.os          = Linux
29 runner.arch        = ARM64
44 git version 2.43.0
46 Python 3.12.3
145 workflow files: 420
146 tracked files:  53042
155 slept fine
160 ##[warning]deliberate warning - proving warnings surface in the run log
165 smoke test finished on gx10-arm64-linux-2 (Linux)
```

The deliberate-failure step was skipped, according to the job metadata. Thus
this run verifies warning capture but not failure injection. Runs
[48180252130](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48180252130),
[48180257071](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48180257071)
and [48180262254](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48180262254)
had overlapping 30-second smoke steps, as shown by their job timestamps;
the sleep alone does not establish overlap without that comparison.

The earlier [evidence review](https://github.com/eltonaguiar/GHACTIONS/blob/main/eltonaguiar/findtorontoevents_antigravity.ca/WORKFLOWS/runner-smoke-test/reviews/REVIEW-EVIDENCE-2026-12-09.md)
calls an `Updating files: 17% (429/2521)` checkout progress line a rate-limit
marker. The original [run 45893540982](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/45893540982)
log line 152 is ordinary checkout progress, not evidence of rate limiting;
the earlier silent-failure classification is unsupported by that line.

## Actionable follow-up

- Correct the earlier rate-limit classification and reconcile the tracker and
  metadata with the limited scope of the successful smoke run.
- Investigate the two jobless branch failures without assuming a root cause.
- If cross-platform readiness is required, dispatch an explicitly targeted
  Windows run and a deliberate-failure run, and verify both outcomes. The
  [workflow](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/5ce62c8607837471041fa222035d368f52673d06/.github/workflows/runner-smoke-test.yml#L12-L34)
  accepts a runner label and optional failure injection. No dispatch was made
  during this review.
