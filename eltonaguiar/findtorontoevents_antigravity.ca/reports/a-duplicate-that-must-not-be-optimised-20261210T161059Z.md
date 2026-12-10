# A duplicate that must not be "optimised": 202 runs/day that buy side-branch coverage

**Measured 2026-12-10T16:10:59Z** over the 24 h to now, and then re-read against the workflows' own comments.

## What the measurement said

One pull request costs **12 workflow runs**. From PR #2082's head commit `a7b90aa6`, resolved run-by-run:

| workflow | event | check |
|---|---|---|
| Secret Scan (M-043) | pull_request | Gitleaks tree scan + Gitleaks PR diff |
| DB Password Leak Guard | pull_request | scan-new-additions |
| guard-bare-git-add | pull_request | guard |
| Workflow PYTHONPATH Guard | pull_request | guard |
| masking-policy-lint | pull_request | lint-masking |
| Workflow lint (actionlint) | **pull_request** | actionlint |
| Conflict Marker Check | **pull_request** | conflict-marker-scan |
| CI Tests | pull_request | test (3.12) |
| Protected Path Guard | pull_request | guard |
| Schedule Guard Gate | pull_request | schedule-guards |
| Workflow lint (actionlint) | **push** | actionlint |
| Conflict Marker Check | **push** | conflict-marker-scan |

Two of those are the **same check twice**, because both workflows declare `push` and `pull_request` with identical
`paths`. Over 24 h:

| workflow | total runs | push on **main** | push on branches | pull_request + dispatch |
|---|---|---|---|---|
| conflict-marker-check | 200 | 42 | **97** | 61 |
| workflow-lint | 200 | 36 | **105** | 59 |

**202 runs/day** are the branch-push leg of a check whose PR leg already ran it.

Note also: three different workflows all name their job **`guard`** (`guard-bare-git-add`, `Workflow PYTHONPATH Guard`,
`Protected Path Guard`), so a red `guard` on a PR does not say which one failed. That is a real observability defect and it
costs nothing to fix later — but it is a naming change to three gates, not a cleanup I should do unasked.

## Why I did not ship the obvious fix

I wrote `push.branches: ['**'] → ['main']` for both files, created a branch, and then read the file.

`conflict-marker-check.yml` line 10, dated **2026-12-09**:

> was `[main, 'copilot/**', 'codebuff/**']`. Everything else was unscanned, and a conflicted merge on
> `fix/forward-trackers-20261209` left 20 workflow files with unresolved markers: every push to that branch fired those
> workflows, each died at YAML parse time with zero jobs, and nothing flagged the cause because this gate never ran
> there. There are 115 `fix/*` branches and 96 `claude/*` branches today, so an allow-list of prefixes cannot cover it.

That is **the same failure mode I reported this morning** in PR #2082 — workflow files that die at parse time with zero
jobs, which is exactly what a conflict-marker gate on every branch catches. The `['**']` scope is one day old, deliberate,
and load-bearing. Scoping it to `main` would have removed **202 runs/day** and silently re-blinded the gate to the class of
defect that motivated it.

I deleted the branch. **This is the third time in this arc that reading the file's own comment reversed my diagnosis**
(after `strategy-performance-no-regression` at W#382 and the `queue: max` pair).

## If someone does want the 202 runs back

The cheaper trade is the opposite one: keep `push.branches: ['**']` and drop the `pull_request` leg, since a same-repo PR's
checks already appear from the branch push. That halves the runs **without** shrinking coverage — but it changes which
event provides a PR's required checks, and it silently stops working for fork PRs (push never fires in the fork). This
repo has one fork, so the risk is small and non-zero; it is still an owner decision, not a cleanup.

## Rule

**A measured duplication is not automatically waste.** Before deleting the second invocation, read why the first one is
scoped the way it is — the cost you are removing may be the coverage that was added yesterday to catch the defect you are
reporting today.
