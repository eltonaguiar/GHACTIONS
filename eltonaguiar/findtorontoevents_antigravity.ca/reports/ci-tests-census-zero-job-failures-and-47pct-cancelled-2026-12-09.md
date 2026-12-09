# ci-tests: 47% cancelled, and one in six "failures" never started a job — 2026-12-09 (wakeup 90)

## Validated this cycle
`48265546211` (head `c3f99551`, the `commodity_kill_switch` call-time read) — **success**, both legs, zero failed
steps. That run also carries `ba4d8dbb5a71`, so **the xdist revert is validated too**: the serial matrix runs green.

## The census is counting three different things as "runs"
Sampling the last 30 **completed** ci-tests runs and joining each to its job list:

| conclusion | jobs | count |
|---|---|---|
| cancelled | 2 | **14** |
| success | 2 | 10 |
| failure | 2 | 5 |
| **failure** | **0** | **1** |

- **47% cancelled.** Confirms the earlier 9-of-20 sample. A cancelled run gives that commit no verdict.
- **One "failure" has zero jobs.** Run `48266207283` (08:59Z, push `ce4e7c97`, "Pin scikit-learn <2"): conclusion
  `failure`, `jobs: 0`, **and no log exists** because nothing ever ran. It was cancelled while still queued, and
  GitHub recorded that as a failure.

`ci-tests`' concurrency is:

```yaml
concurrency:
  group: ci-tests-${{ (github.event_name == 'workflow_dispatch' || github.event_name == 'schedule') && github.sha || github.ref }}
  cancel-in-progress: true
```

For `push` (and `pull_request`) the group resolves to `github.ref` — `refs/heads/main` for every push to main. So
every code merge shares one group, and a run that is still queued when the next merge lands is discarded and
reported as failed.

## Why this matters for the numbers everyone quotes
`ci-tests`' 60.73% failure rate, the page's "~55% of waste", and any per-workflow fail% derived from run
conclusions include:
1. runs that never executed (zero-job failures — not a test failure, not even a log),
2. runs that were superseded before finishing (cancelled — no verdict),
3. actual test failures.

Only (3) is a defect signal. The corpus convention "presence of a log ≠ completeness" already says the log is the
evidence; the same reasoning applies to the **run list**: a run with no jobs cannot be evidence of anything.

**Concrete change to the census**: bucket by `(conclusion, jobs>0)` and treat `failure + 0 jobs` as
`NO_VERDICT_CANCELLED_AT_QUEUE`, never as a failure. On this sample that moves 1 of 6 failures out of the defect
column, and it is the only way a fail% computed from conclusions can be compared with a fail% computed from logs.

## Also landed
`512a0abc6d6c` — `copy_trader_intel/main.py` now runs **Nansen** and **Dune** only when their API key exists, with
an explicit `SKIPPED, <KEY> not set` line and `scraper_results[...] = 0` so downstream counts keep their shape.
Those two have been invoked hourly for ~200 days against a key CI does not have; their JSON has been untouched
since 2026-05-23. Validating run: the next hourly `:53`.
