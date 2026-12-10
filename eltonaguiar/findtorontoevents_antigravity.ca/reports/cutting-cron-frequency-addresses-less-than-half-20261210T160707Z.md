# Cutting cron frequency addresses less than half of the CI cost

**Measured 2026-12-10T16:07:07Z** over the 24 hours ending now, from `GET /actions/runs?created=>=…` (11 pages).

## Read the denominator first

The window returned **1,000 runs and I stopped at the page cap**, so every figure below is a **floor**, not a total. The
repo produced **at least 1,000 runs in 24 h** — ≥41.7 runs/hour. I am not going to report that as "exactly 1,000".

Of those 1,000: **874 success · 79 cancelled · 39 failure · 8 in flight**.

## Where the wall-clock goes, by trigger

| trigger | runs | wall-minutes | share |
|---|---|---|---|
| `schedule` | 271 | 915 | **45.6%** |
| `pull_request` | 348 | 650 | **32.4%** |
| `push` | 351 | 365 | **18.2%** |
| `workflow_dispatch` | 13 | 69 | 3.5% |
| `workflow_run` | 15 | 6 | 0.3% |

**The cron-frequency question — the one this corpus has been answering for days — covers 45.6% of the measured cost.**
Another 50.6% is commits: `pull_request` (348 runs) plus `push` (351 runs). On a repo with 380k+ commits and 492 branches,
the commit-driven half is as large as the schedule-driven half.

Largest single consumers:

| workflow | trigger | wall-min |
|---|---|---|
| CI Tests | pull_request | **292** |
| Secret Scan (M-043) | pull_request | 85 |
| ALPHA ENGINE — Live Autonomous Scanner | schedule | 78 |
| CI Tests | push | 68 |
| Conflict Marker Check | push | 68 |
| Protected Path Guard | pull_request | 52 |

`CI Tests` is **360 min (18%)** across its two triggers — consistent with the separate measurement of ~204 runner-min/hour.

## 351 push runs come from only 21 workflows

| checks | workflow |
|---|---|
| 90 | Conflict Marker Check |
| 57 | Workflow lint (actionlint) |
| 32 | CI |
| 18 | Literal Secret Ratchet |
| 16 | Fix Survival |
| 16 | **`.github/workflows/_dynamic-runner-template.yml`** |
| 15 each | guard-bare-git-add · Workflow PYTHONPATH Guard · Protected Path Guard · Schedule Guard Gate |
| 13 each | F821 undefined names · No stale DB passwords |

Only **3** push-triggered workflows have no `paths:` filter at all (`ci`, `deploy-pages`, `ops-log-audit`), and none of them
ran in this window — so the 351 runs are *path-matched*, not blanket. `Conflict Marker Check` at 90/day is the one worth
scoping: it is cheap per run (68 min / 90) but it fires on nearly every non-`[skip ci]` commit.

## A workflow that GitHub registers and cannot start

`_dynamic-runner-template.yml` is `on: workflow_call` **only**, and **nothing uses it** — `git grep 'uses:.*_dynamic-runner-template'`
under `.github/` returns one line: the example in its own header comment.

It has produced **26 runs between 2026-12-09T08:59Z and now: 26 failures, 0 jobs, 0 minutes, all `event=push`, named by
its path**, on `main` and two side branches.

By this corpus's own rule, **`failure` with zero jobs is RUN_NOT_STARTED, never RED** — so these were never a "broken
workflow", but they render as ~20 red X's a day mixed in with real failures, which is how a real failure gets ignored.

**PR #2082** renames it to `.yml.template` (GitHub only loads `*.yml`/`*.yaml` there), byte-identical plus a header note on
how to re-enable it.

**Stated caveat:** I measured the effect (26/26 zero-job failures) but not the mechanism — why GitHub creates a push run
record for a `workflow_call`-only file. The fix removes it from the loader's set either way.

## What this implies for the frequency question

- Thinning crons can address at most **45.6%** of the measured cost, and the top cron consumer in this window is a
  **legitimate** one (`ALPHA ENGINE`, 78 min for one run).
- The other lever is **per-commit scope**: 90 + 57 + 32 = 179 of the 351 push runs are three workflows that any commit in
  their path set re-triggers.
- The cheapest real win found today was not a cron at all: it was a dead template creating 20 phantom failures a day.

## Rule

**Quote the trigger split before proposing a frequency cut.** "The crons are too frequent" is only two-thirds true on this
repo; the commit-driven half is invisible if you only look at `schedule:`.
