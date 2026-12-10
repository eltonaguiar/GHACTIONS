# The 56 non-scheduled active workflows: what actually calls them

**Measured 2026-12-10T00:45Z** from `INDEX.json` (`workflow_state == active`, `event_type != schedule`) plus one API call
per workflow for lifetime run totals and last activity.

## The population

| trigger | count |
|---|---|
| `pull_request` | 23 |
| `workflow_dispatch` | 13 |
| `push` | 9 |
| `workflow_run` | 4 |
| `unknown` | 4 (GitHub-managed: copilot, dependabot, pages, update-graph - 404 on the runs API, expected) |
| `workflow_call` | 3 |

By lifetime run count: **25 have >= 30 runs, 17 have 3-29, 9 have 1-2, 1 has never run.**

## The regulars

| runs | last | event | workflow |
|---|---|---|---|
| 27,812 | 0h | workflow_run | `deploy-competition-to-site` |
| 11,015 | 1h | pull_request | `no-stale-db-passwords` |
| 10,403 | 0h | pull_request | `conflict-marker-check` |
| 4,936 | 1h | workflow_run | `torontoevent-deploy-competition` |
| 2,322 | 14h | pull_request | `money-ready-registry-gate` |
| 1,751 | 1h | push | `ci` |
| 1,708 | 0h | pull_request | `db-password-leak-guard` |
| 1,398 | 0h | pull_request | `workflow-lint` |
| 1,309 | 0h | pull_request | `tribunal-runtime-gate` |
| 1,186 | 0h | pull_request | `protected-path-guard` |
| 1,030 | 0h | pull_request | `masking-policy-lint` |
| 690 | 1h | pull_request | `panel-filename-guard` |
| 611 | 0h | pull_request | `schedule-guard-gate` |
| 600 | 1h | pull_request | `walkforward-gate` |
| 498 | 4h | pull_request | `verification-tests` |
| 398 | 1h | pull_request | `f821-gate` |
| 352 | 8h | pull_request | `quant-auditor-fast-pr` |
| 288 | 14h | workflow_run | `deploy-fte-index` |
| 259 | 14h | workflow_run | `deploy-fte-events-json` |
| 247 | 0h | pull_request | `workflow-pythonpath-guard` |
| 162 | 1h | pull_request | `validation-gates` |
| 148 | 14h | workflow_dispatch | `kimi-fetch-movies` |
| 56 | 14h | pull_request | `hypothesis-registry-guard` |
| 33 | 14h | workflow_dispatch | `runner-smoke-test` |
| 30 | 7h | pull_request | `prereg-denominator-guard` |

## Three dispositions, each with the evidence for it

**1. `workflow_run` deploys - 27,812 runs is structural, leave it.** `deploy-competition-to-site` fires on
**eight** upstream workflows with `types: [completed]`. GitHub cannot filter on conclusion at the trigger, so a run is
created for every completion - success, failure or cancelled - and the job's own
`if: ... github.event.workflow_run.conclusion == 'success'` skips the rest. The FTP work is additionally diff-gated by a
sentinel check (measured 2026-12-09: 4 SKIP / 4 DEPLOY in a sample of 8, ~30-40 s per no-op). Narrowing the upstream list
would cut thousands of run entries but risks silently not deploying one that matters - a far worse failure than ~10 min/day
of no-op runners. `torontoevent-deploy-competition` (4,936 runs) is the same shape with four upstreams.

**2. PR guards - already path-filtered, no harm.** `no-stale-db-passwords` (11,015 lifetime runs) carries a comment
recording that it had **no** path filter and ran on every PR - "1,159 runs in the 7 days to 2026-12-09, the most-run
workflow of all 385 active ones" - and now has one. `conflict-marker-check` (10,403) got recursive path filters in PR
#1845. Runs scale with PR volume, not with time, which is the correct shape for a gate.

**3. Dispatch-only probes - keep, and they cost nothing.** The 1-2 run group is almost entirely manual ops tools:

- `ops-ftp-docroot-probe` (2 runs)
- `ops-ftp-docroot-test` (1 run)
- `ops-ftp-locate` (2 runs)
- `ops-ftp-matrix` (1 run)
- `ops-ftp-names` (1 run)
- `ops-ftp-php-test` (2 runs)
- `ops-htaccess-audit` (1 run)

A `workflow_dispatch` workflow consumes nothing until someone dispatches it. Deleting them removes a documented
capability (FTP docroot probes, htaccess audit) to save zero minutes. The right time to review them is before the next
re-enable, not now.

## The one thing worth fixing

`money-ready-registry-gate` has **2,322 lifetime runs** and last ran 13.9 h ago - the third-biggest PR-side count after the
two guards above, for a gate whose output is a registry file. Worth a look at what it gates before deciding, but unlike
the deploys its churn is genuinely optional.
