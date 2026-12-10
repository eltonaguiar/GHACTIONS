# `workflow-lint`'s 15.3% failure rate, diagnosed

The corpus has carried "`workflow-lint` 808 PR runs at 15.3% failure, undiagnosed" for a day. It is now measured and
explained, and the number is **not** a flakiness rate.

## Current rate: 4 of 100, not 15.3%

`GET /actions/workflows/workflow-lint.yml/runs?per_page=100`, 2026-12-10T01:05Z:

| conclusion | count |
|---|---|
| success | 83 |
| cancelled | 13 |
| **failure** | **4** (4.0%) |

The published 15.3% comes from the CSV usage export over a longer window that includes the period when a duplicate key in
`master-picks-health.yml` made that file invalid. Quote both with their window or neither.

## All four failures were the gate working

| run | branch | failing step | what it caught |
|---|---|---|---|
| `48409938993` | `fix/claudes-ftp-rebuild` | `actionlint (structural errors only)` | `master-picks-health.yml:12:3: key "PYTHONPATH" is duplicated in env` |
| `48418694154` | `fix/gha-quality-job-timeouts-20261` | `actionlint` | `timeout-minutes` on `uses:` calls in 3 files + `property "dow"/"hour" not defined` |
| `48418728398` | same branch, PR head | `actionlint` | same |
| `48357678452` | `dedup-approach-upload` (#1824) | `No hourly-or-faster cron fires at minute 0` | an hourly cron at minute 0 |

Every one is a real structural error in a branch, caught before merge. There is no evidence of flaky linting in this
window - and the `MIN_FILES=300` guard printed `workflow files matched: 418/420` on every failing run, so the gate also
proved it was linting a real tree rather than an empty one.

## Three of the four are now stale

- **`master-picks-health.yml` is fixed on `main`.** Its own comment records the mechanism: "The duplicate `PYTHONPATH: '.'`
  added here on 2026-12-08 made the whole workflow file invalid, so GitHub refused to start any job ("failure", 0 jobs)".
  That is the same zero-job class as `money-ready-registry-gate` in `reports/zero-job-runs-2026-12-10T0040Z.md` - a
  duplicated YAML key silently removes a workflow, and no log-based method can see it.
- **`fix/gha-quality-job-timeouts-20261` no longer exists** as a branch. It never had a PR. Its head pushed
  `timeout-minutes` onto reusable-workflow `uses:` steps, which actionlint rejects because the timeout belongs inside the
  called workflow; that branch also introduced `github.event.schedule.dow` / `.hour`, properties `github.event.schedule`
  does not have (it is a cron string). Verified against `origin/main`, which is clean at all four cited lines.
- **PR #1824's minute-0 cron is gone from its head.** Diffed every `cron:` under `.github/workflows/` between `main` and
  `origin/dedup-approach-upload`: main has exactly one minute-0 hourly cron and it is in `disabled/paper-trading.yml.retired`;
  the branch has none.

## What is actually wrong with #1824

Not the cron. **Its head `b44b6f15d2b1` has 0 check-runs** - CI has never run on the commit the merge button would use,
for a PR of 129 files / +27,835 lines that modifies `.github/actionlint.yaml`, the gate's own admission list. It has been
idle ~8 h with `mergeable_state: unknown`. Flagged on the PR (comment `7571201519`); the only run ever recorded for the
branch is the stale 17:07Z one.

**Conclusion:** the lint gate is healthy and its failures have been informative. The published 15.3% describes a window
during which a workflow was structurally invalid, not a gate that misfires; today's rate is 4%, and the open risk is a
mega-PR that has never been linted at all.
