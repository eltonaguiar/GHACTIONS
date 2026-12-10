# 2026-12-10T10:20Z — four runs have been "queued" since 2026-12-07 and cannot be cancelled

## What they are

```
47900249436  2026-12-07T19:22  Multi-Asset Copytrader Scanner v2  queued  jobs=0
47899650191  2026-12-07T19:13  Swarm State Sync                   queued  jobs=0
47899532422  2026-12-07T19:12  CI                                 queued  jobs=0
47899532172  2026-12-07T19:12  Verification Tests                 queued  jobs=0
```

All four are on `main`, all report `status: queued`, and **none has a single job**. `updated_at` equals
`created_at` to the minute - nothing has happened to them in three days.

## Why they cannot be cancelled

```
$ gh api -X POST repos/.../actions/runs/47899532422/cancel
gh: Cannot cancel a workflow run that has not been queued yet. (HTTP 4xx)
```

That message is the tell: these runs never reached job instantiation, so there is nothing to cancel. Two of the four
workflows - `Verification Tests` and `Multi-Asset Copytrader Scanner v2` - **no longer exist on `main`** (their YAML is
gone), and `ci.yml`'s concurrency group is `ci-${{ github.sha }}`, which nothing can block. So they are not waiting their
turn in a queue; they are orphaned records GitHub will not transition.

## Why it matters for the corpus

- They are invisible to every failure metric: no jobs, no conclusion, so `failure_pct` never sees them and `wasted
  minutes` is unaffected - but any "queued" count does see them and reads as backlog.
- They are **not** the same class as the zero-job runs already tracked in `check_workflow_runnability.py`, which are
  runs that *completed* with zero jobs. These never complete at all.

## What is NOT a problem (checked, so it is not re-investigated)

`DNA Genome Daily Pipeline` run `48519081761` (my 09:52 dispatch) is also `pending` with 0 jobs - but that one is
**correct**: the workflow declares `concurrency: group: genome-daily, cancel-in-progress: false`, and scheduled run
`48513104463` (09:18) is still `in_progress` in that group. The dispatch will start when it finishes. Runs waiting on
concurrency have no jobs yet, which is why it looks identical to the orphans. The distinguisher is age: minutes, not days.

Also checked and healthy: three self-hosted runners (`gx10-arm64-linux`, `-2`, `-3`) are **online and idle**, and
`ACTIONS_RUNNER_LABEL` is not set, so `vars.ACTIONS_RUNNER_LABEL || 'ubuntu-latest'` resolves to `ubuntu-latest`.

## Remedy

There is none available through the API. Options, in order of preference:

1. Leave them: they consume no runner minutes and cannot block anything (two have no workflow to run, and `ci.yml`'s group
   is per-SHA). Document them so the next "queued backlog" reading is not mistaken for a live problem.
2. If a clean queue count matters, they need GitHub-side intervention (UI cancel is refused for the same reason).

Corpus rule to carry forward: **a run with zero jobs and `updated_at == created_at` is orphaned, not queued.** Age is the
only reliable distinguisher from a legitimate concurrency wait.
