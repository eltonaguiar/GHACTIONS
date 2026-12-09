# What the review system is missing — four axes and the decision rules

Written 2026-12-09 after measuring the corpus (`INDEX.json`, 442 entries) and the 19 currently
open PRs. The current corpus answers *"what is this workflow and did its last run pass?"*.
It cannot answer the questions below, because it stores no `ref`, no run-time distribution and
no dependents. These are the checks worth giving Hermes.

## Axis 1 — reachability: which ref does the file live on? (MISSING, and it invalidates "scheduled")

The corpus has `workflow_state` (`active` 405 / `disabled_manually` 14 / `not_in_api` 23) but no
`ref`. That is why a workflow can be labelled `event_type: schedule` and still be dead:

- **`schedule:` only fires on the default branch.** A cron in a workflow file that exists only on
  a feature branch never runs. "Scheduled" describes the trigger, not the fact.
- **A workflow YAML on `gh-pages` never executes.** That branch is static output; committing a
  workflow there is residue and should be deleted.
- A workflow that exists in the API but not on `main` is about to disappear on the next cleanup,
  or it is the content of an unmerged PR.

**Check to add:** for every entry store `ref_present: {main: bool, gh_pages: bool, pr_head: [n...]}`
and a derived verdict:
| state | verdict | action |
|---|---|---|
| on main, runs | normal review | — |
| on main, cron, 0 runs in 30d | `STALE_CRON` | disable or fix the trigger |
| only on a branch | `BRANCH_ONLY` | won't run until merged; stale PR => close it |
| only on gh-pages | `INERT_RESIDUE` | delete |
| in API, absent from main | `GHOST` | the file is gone, the record is not; drop the entry |

## Axis 2 — is it one-off, or does it actually run? (MISSING: needs a run-time shape, not a count)

A run count cannot tell "used" from "we tried it once". The corpus already keeps logs and run
metadata; derive four numbers per workflow and classify mechanically:

`runs_30d`, `distinct_days_30d`, `max_gap_days`, `burst_share` (fraction of runs inside any single
hour).

| class | rule | meaning | code review? |
|---|---|---|---|
| `REGULAR` | distinct_days >= 5 and max_gap <= 2x median interval | real usage | yes |
| `BURST_ONLY` | burst_share >= 0.8 | **someone was fixing it**; not usage | no — defer |
| `ONE_OFF` | runs_30d <= 3 and none in 30d | dead or manual | no — archive candidate |
| `NEVER_RAN` | 0 runs | unknown, not safe | only if it writes a published surface |

`BURST_ONLY` is the direct answer to *"does it only show a recent run because we recently tried
it?"* — the timestamps say so, and the corpus already holds them. Today's own data shows the
fingerprint: many dispatch workflows last ran within minutes of **2026-12-08T21:50Z**, a batch
fix cycle, not organic use.

## Axis 3 — is disabling safe? (MISSING: dependency edges)

Disabling is normally free: a disabled workflow consumes nothing and cannot be triggered. It is
**not** free in exactly three cases, all detectable without guessing:

| blocker | detector | why disabling breaks things |
|---|---|---|
| **required status check** | branch protection `required_status_checks.contexts` vs the workflow's job names | a required check that can never report blocks every PR forever |
| **`workflow_run` parent** | any other workflow with `on: workflow_run: workflows: [<this>]` | the child silently stops triggering; no error appears |
| **`workflow_call` reusable** | another file with `uses: ./.github/workflows/<this>` | every caller fails at once |

Everything else is a cost-vs-noise judgement, not a risk. The measured stakes: enabled-and-hot
costs minutes (`ci-tests` 14,106 of 156,398), enabled-and-cold costs ~0 compute but inflates the
"active" denominator (405) and can occupy a concurrency group.

**Check to add:** store `dependents: {required_check: bool, workflow_run_children: [..], callers: [..]}`
and refuse a `DISABLE` recommendation when any is non-empty.

## Axis 4 — branch-only and PR state: what must be pushed?

An open PR that touches `.github/workflows/` is a change to the thing under review, and it is
neither "reviewed" nor "running". Today **8 of 19 open PRs** touch workflows or scripts
(#1726, #1724, #1723, #1721, #1666 with 20 files, #1652, #1647 with 20 files, #1620).

Rules worth encoding:
- A **stale PR touching workflows** (>7 days, no review) is code rot: close it or convert its
  content into a note. A workflow fix that never lands is worse than none, because the corpus
  keeps showing the unfixed state as `PROVISIONAL_GREEN`.
- **Do not merge to "push" a workflow.** Merging for the sake of having it on main is how the
  estate reached 405 active files. If a workflow is not wanted, delete it on main, do not park it
  on a branch.
- On merge, the only valid evidence is **the run on the merged sha**. A green PR run proves the
  branch, not main.

## Axis 5 — post-fix verification (their last point): make it a state machine, not a promise

"No fix without a validation run" exists in the protocol but has nothing that enforces it. Add a
`VERIFY.md` per fix with five fields the collector can fill automatically:

```
failing_run:      <id> + the cited log line
fix_commit:       <sha>
validation_run:   <id> on merged sha, conclusion
effect_seen:      the side effect expected (payload stamp moved, issue deduped, file written)
hold:             next 3 scheduled runs still green
```
Rules: a `RED` fix without `validation_run` inside 24h reverts to `PROVISIONAL_GREEN`. A fix with
`validation_run` green but `effect_seen` absent is `SILENT_FAILURE`, not fixed — the exact class
this repo keeps producing (a step that warns instead of failing; `alpha-engine-daily-picks`
upload does this today).

## The four questions in one line each

1. **Non-scheduled, is it harm to keep enabled?** No compute harm; the risks are a required-check
   dependency, a `workflow_run` child, or a reusability caller. Otherwise it is inventory noise.
2. **Do we need to review its code?** Only if `REGULAR`, or if it writes a published surface
   (deploy/ftp/pages/audit) even once. `BURST_ONLY`/`ONE_OFF` code review is deferred by rule.
3. **Not on main / gh-pages — push it?** Branch-only means it cannot run; a cron there is dead.
   On gh-pages it never runs at all. Decide per PR: merge or close, never park.
4. **Open PRs — push them?** Only the ones whose change you still want, and then the evidence is
   the run on the merged sha. Stale workflow PRs get closed, not merged.

## What to build first (cheapest, highest value)
1. Add `ref_present` + `dependents` to `meta.json` (two API calls per workflow, no log parsing).
2. Compute the run-time shape from the run JSON already stored; emit `REGULAR/BURST_ONLY/ONE_OFF`.
3. Encode the disable-refusal rule against `dependents` — that is the only place a wrong
   recommendation actually breaks the repo.


## Correction + measured hardening gaps (2026-12-09, second pass)

**Correction:** I wrote earlier that `ci-tests.yml` has an "18-entry matrix" and proposed cutting it.
That was wrong — it came from counting `- ` dashes, which matched comments and steps. The actual
block is:
```yaml
strategy:
  fail-fast: false          # deliberate: fail-fast made 3.12 failures appear as 3.11
  matrix:                   # cancellations, so chronic failure looked like a timeout
    python-version: ['3.11', '3.12']
```
**Two entries, already the right shape.** The cost is 849 runs at 16.6 min average, not matrix
fan-out. Do not "shrink the matrix"; fix the failure.

**Measured gaps from the hardening checklist** (scanned the 442 stored YAMLs):

| gap | count | highest-run offenders |
|---|---|---|
| `pull_request` with no `branches:` filter | 27 | no-stale-db-passwords (1,072 runs), ci-tests (849), workflow-lint (808), protected-path-guard (779), conflict-marker-check (733) |
| `pull_request` with no fork guard (`head.repo.full_name`) | 32 | same set |
| `push` with no `paths:` filter | 4 | ci.yml (895), protected-path-guard (779), ops-log-audit (376) |
| matrix >= 6 entries | 3 | mutation-lab (26), ml-gatekeeper-train-ab (12) |

Reading: the big wins are (a) `paths:` on `ci.yml` and `protected-path-guard`, which fire on every
push and are not path-scoped; (b) `branches: [main]` on the 27 PR workflows so a branch push does
not run the full gate set twice (push + PR); (c) fork guards are defence-in-depth, low priority on
a public repo because fork PRs already receive a read-only token.
