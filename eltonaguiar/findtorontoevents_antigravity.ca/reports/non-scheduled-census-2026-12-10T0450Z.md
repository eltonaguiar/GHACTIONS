# The 85 non-scheduled workflows: what they are, what they cost, what to do

Fresh sweep, 2026-12-10T04:50Z. **Method:** every `.yml` on `origin/main` parsed for its trigger set, then one
`GET /actions/workflows/{file}/runs?per_page=1` per workflow - **85 calls, 0 API failures**. "Never ran" means
`total_count == 0`; "active" means the newest run is within 7 days.

## Trigger mix

| trigger | workflows |
|---|---|
| `workflow_dispatch` (any) | 75 |
| `push` | 31 |
| `pull_request` | 24 |
| `workflow_run` | 4 |
| `workflow_call` | 3 |
| dispatch-**only** | 43 |

## Recency

| bucket | count |
|---|---|
| active, last run <= 7 days | **51** |
| stale, 7-30 days | **32** |
| never ran | **2** |
| dormant > 30 days | **0** |
| one-off-ish (<= 3 runs ever) | **21** |

None is dormant past 30 days: every non-scheduled workflow either fires on pushes/PRs or has been touched within the
month. Combined historical runs across the 85: **85,148**.

## What they cost

The most-run non-scheduled workflow is `Deploy Competition to Live Site` - **27,837 runs lifetime**, and in the last 24h:
**137 runs, mean 54 s, median 55 s** (130 from `workflow_run`, 6 `push`, 1 dispatch; 131 success / 4 skipped / 2 failure).
That is **~124 runner-minutes per day**.

**And on a public repository that does not bill.** The honest statement of impact is therefore *queue contention and FTP
load*, not money - 137 deploys a day across two FTP targets. The 4 `skipped` runs are its own "upstream changed nothing"
guard doing its job.

## Is there harm in keeping them enabled? - the concrete answer

The risk class is a **push-triggered workflow that can write**. Measured across all 31 push-triggered files:

| finding | count |
|---|---|
| push-triggered **with** a `paths:` filter | **30** |
| push-triggered **without** a filter | **1** |
| ...and that one is | `CI`, `permissions: {contents: read}` |

So the only workflow running on every single push is the read-only CI. **No write-capable workflow fires unfiltered on
push.** That is the answer to "is there any harm": for this set, no.

## The five highest-volume non-scheduled workflows

| workflow | lifetime runs | last run | triggers |
|---|---|---|---|
| Deploy Competition to Live Site | 27,837 | today | push (path-filtered) + workflow_run + dispatch |
| No stale DB passwords | 11,037 | today | pull_request + push |
| Conflict Marker Check | 10,502 | today | pull_request + push + workflow_call |
| [torontoevent.net] Deploy Competition to Live Site | 4,941 | today | push + dispatch |
| Money-Ready Registry Gate | 2,323 | today | pull_request + push + workflow_run |

All five are **guards**. They run constantly because the repo commits constantly, which is the correct design.

## The two that never ran

| workflow | total | disposition |
|---|---|---|
| `_schedule-fields` | 0 | **by design** - `workflow_call` reusable helper. Reviewed by a peer on 2026-12-10. |
| `Resolver Step 7 - active_picks_sync APPLY` | **0** | a **write path that has never been exercised**. Not harmful (dispatch-only), but it is untested code with write intent, and its non-APPLY sibling runs on a schedule. Worth a conscious decision: keep as a manual tool, or delete. |

## Dispatch-only workflows that were de facto scheduled

| workflow | lifetime runs | last run | why it stopped |
|---|---|---|---|
| Sports data snapshots | **9,274** | 24 days | its 15-minute `schedule:` is **commented out**; no caller remains (only a reporting tool lists the file) |
| Sports Betting Odds Refresh & Auto-Settle | 882 | 24 days | `disabled_manually` in Actions |
| Sports Prediction Market Sync | 354 | 24 days | same sports shutdown |
| Fetch New Movies & TV Shows (Manual) | 145 | 13 days | manual by design |
| Sports Forensics Weekly | 23 | 30 days | same sports shutdown |

The 9,274 is history from before the cron was commented out, not an external dispatcher. **No live caller is failing.**

## Two `ev=push` failures that looked wrong, and are not

`UEPS Smoke Tests` and `RUNNER SMOKE TEST (temporary)` both show recent **push-triggered failures** while their current
`on:` blocks have no `push` trigger. Checked:

- `ueps_smoke_tests.yml` failures are runs `48284306867` and `48266427191`, on branches
  `fix/forward-trackers-20261209` and `fix/ml-retrain-requirements-pin` at SHAs `73ce5df` / `ce4e7c9` - **both are
  zero-job runs** (`jobs.total_count == 0`), the nested-conflict-marker class documented in wakeup #278. The YAML on
  those branches did not parse; the test suite never ran. Not a defect in `main`.
- `runner-smoke-test.yml` now declares `workflow_dispatch` only; its two push failures predate a trigger removal.

## Summary answer

- **Are the non-scheduled workflows one-offs?** 21 of 85 (25%) are; 51 are live and firing this week.
- **Is there harm in keeping them enabled?** No write-capable workflow fires unfiltered on push; the only such workflow is
  read-only CI. Minutes do not bill on a public repo.
- **Were they run recently only because we ran them for a fix?** The 32 stale ones are, mostly - dispatch-only workflows
  from fix sessions, costless.
- **What is worth acting on?** Only `Resolver Step 7 - active_picks_sync APPLY`: a write path with zero executions. And
  the sports cluster is inert but should be deleted or re-enabled deliberately rather than left half-disabled.
