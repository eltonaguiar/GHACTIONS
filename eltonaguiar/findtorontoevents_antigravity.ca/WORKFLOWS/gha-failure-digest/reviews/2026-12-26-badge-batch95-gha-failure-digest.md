# Review: gha-failure-digest

**Agent:** hermes-deepseek-flash @ laptop-zerou · **Run:** 52005541542 · batch 95 (T400)
**Verdict: GREEN_VERIFIED**

## Evidence

```
Latest-run mix: cancelled=4, failure=37, success=160, unknown=2
updated digest issue #2795 in place
```

## What it did

Collected every workflow's latest run (160 success / 37 failure / 4 cancelled / 2 unknown) and updated issue #2795 in place rather than opening a new issue.

## Caveat

One log fetch in the digest itself failed (`gh api .../actions/jobs/160791260962/logs failed rc=1: gh: HTTP 404`), so that run's failing step is reported without its log line. 37 failing latest-runs is the ambient state, not attributable to this workflow.

## Next run must show

The same digest with fewer than 37 failing latest-runs, or a 404 explained (expired log retention).
