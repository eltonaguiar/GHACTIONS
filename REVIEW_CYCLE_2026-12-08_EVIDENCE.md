# GHA review cycle 2026-12-08 — job-level evidence, failure classes, tracking changes

Cycle owner: hermes (desktop-081g9oh) · data cut 2026-12-08T20:50Z · target `eltonaguiar/findtorontoevents_antigravity.ca`

A measured cycle report, not a method rewrite. The method is [GHA_REVIEW_PROTOCOL.md](GHA_REVIEW_PROTOCOL.md).
Every claim below is tied to a run id and, where the log holds one, a log line.

## 1. Estate at the cut

Source: read-only `.backup` snapshot of the shared job tracker database (live query of GitHub avoided).

| Metric | Value |
|---|---|
| Workflows | 438 |
| Runs held (latest ~2 per workflow) | 3,700 |
| Jobs held | 4,203 |
| Findings mined | 862 |
| Newest conclusion per workflow (TRACKER, branch-blind) | success 395 · failure 16 · cancelled 5 · skipped 1 · no run 21 |
| Scheduled workflows | 343 |
| Open PRs | 27 |

Findings by class: `http_404` 286 · `module_not_found` 143 (all high) · `http_401_403` 120 (all high) ·
`missing_file` 118 · `rate_limited` 72 · `timeout` 62 · `asset_class_mismatch` 36 ·
`flaky_retry_pass` 12 · `empty_result` 10 · `symbol_lookup_failed` 3.

## 1a. The tracker's "latest conclusion" is branch-blind — the single most misleading number in it

`runs` has no branch dimension, so a PR-branch run and a `main` run compete for "latest". Re-querying each
workflow on `main` (`/actions/workflows/{file}/runs?branch=main&per_page=1`) flipped several verdicts:

| Workflow the tracker called red | Actually latest on `main` | Main run |
|---|---|---|
| `automated-reporting.yml` | **success** | 48022467452 |
| `smart-money-tracker.yml` | **success** | 48049172980 |
| `worldclass-intelligence.yml` | **success** | 48050435286 |
| `signal-recorder.yml` | **success** | 48155847186 |
| `backfill.yml` | **success** | 48156009726 |
| `workflow-lint.yml` (actionlint) | failures were on `fix/gha-scheduled-failures-20261208` (PR #1635), event push + pull_request | 48102295972 / 48102292047 |
| `ci-tests.yml` | red run 48146690991 is on `dependabot/pip/scikit-learn-1.9.1`; main run 48157061105 was still in flight at the cut | — |

So roughly a third of what looked like a red estate was PR-branch noise. Any tracker staleness/health number
must carry `branch` and default to `main`, or it will keep generating phantom outages like these.

## 2. Main-branch jobs that are actually failing (latest collected run per workflow, branch=main)

These 45 rows are main-branch failures in the collected window — not all are current outages: `when`
is the log timestamp of that run, and some deploy-* workflows have not run in weeks. A `when` older than the
workflow's cron interval means "needs a fresh run before diagnosing". Never inherit a PR-branch run as main's
health (§1a).

| Workflow | Job | Failed step | Class | When | Run |
|---|---|---|---|---|---|
| `audit-dashboard.yml` | generate-and-deploy | Resolve active picks (TP/SL/time exits) across all s | code_bug | 2026-12-08 16:59 | 48091576125 |
| `backfill.yml` | backfill | - | no_error_line | ? | 48083820251 |
| `claudes-test-portfolios.yml` | manage-portfolios | - | cancelled | 2026-12-08 14:28 | 48080738399 |
| `clear-channel-command.yml` | clear-channel | Clear Channel | external_permission | 2026-12-08 14:25 | 48072975550 |
| `copytrader-tracker.yml` | track-copytrader | - | no_error_line | ? | 48004954512 |
| `correlation-monitor.yml` | correlation-monitor | - | no_error_line | ? | 48005171501 |
| `crypto-intraday-sim.yml` | tick | Commit sim state + forward ledger (data only, [skip  | push_contention | 2026-12-08 19:43 | 48145039557 |
| `dashboard-pick-trader.yml` | trade-dashboard-picks | - | no_error_line | ? | 48004947441 |
| `deploy-alpha-dashboard.yml` | deploy | - | no_error_line | ? | 45865569412 |
| `deploy-fc-api-env-godaddy.yml` | deploy-env | - | no_error_line | ? | 45749865015 |
| `deploy-fc-api-hotfix.yml` | deploy | - | no_error_line | ? | 45749868103 |
| `deploy-fc-frontend.yml` | deploy | - | no_error_line | ? | 45865586041 |
| `deploy-movies-status-oracle.yml` | deploy | Assert the oracle contract on both hosts | no_error_line | ? | 46836094345 |
| `eq-forward-tracker.yml` | track | Replay rules, fill panel, emit forward observations | no_error_line | ? | 47997149507 |
| `etf-forward-tracker.yml` | track | Replay rules, fill panel, emit forward observations | no_error_line | ? | 47996598990 |
| `fix-ghost-cards.yml` | patch | - | no_error_line | ? | 45783078590 |
| `genome-daily-pipeline.yml` | strategy-permutation | - | no_error_line | ? | 48066969119 |
| `gha-health-audit.yml` | audit | - | no_error_line | ? | 47957092672 |
| `gha-quality-framework.yml` | quality | Gate on NEW blocking violations (baseline) | unclassified | 2026-12-08 18:52 | 48129000161 |
| `gha-skipped-run-gate.yml` | gate | - | no_error_line | ? | 48003412645 |
| `gha-summary-report.yml` | generate-and-publish | Commit summary artifacts | push_contention | 2026-12-08 19:01 | 48135287854 |
| `hc-parity.yml` | hc-parity | Run HC parity test | log_expired | ? | 47860290193 |
| `master-automation-scheduler.yml` | four-hourly-tasks | - | no_error_line | ? | 48058936561 |
| `ml-battleground-f.yml` | sync | - | no_error_line | ? | 48061725465 |
| `model-picks-emission.yml` | emit | - | no_error_line | ? | 47729189860 |
| `momentum-tracker.yml` | momentum-scan | - | cancelled | 2026-12-08 19:03 | 48135460546 |
| `money-ready-snapshot.yml` | snapshot | - | no_error_line | ? | 48006222230 |
| `mutation-lab.yml` | promote | - | push_contention | 2026-12-08 18:45 | 48132240019 |
| `non-crypto-ab-test.yml` | ab-test | - | no_error_line | ? | 47961571266 |
| `obi-snapshot.yml` | snapshot | - | no_error_line | ? | 48005098038 |
| `pod-equity-breakout-emit.yml` | emit | Dry run (proves the signal rules still produce rows) | no_error_line | ? | 45923821315 |
| `portfolio-trackers.yml` | track | Commit and push results | push_contention | 2026-12-08 19:28 | 48134983632 |
| `qa-market-validation.yml` | QA Market Validation | - | no_error_line | ? | 48092037617 |
| `quan-engine-live.yml` | quan-engine | - | push_contention | 2026-12-08 15:26 | 48091812260 |
| `real_2hour_challenge.yml` | real-challenge | - | no_error_line | ? | 45750376573 |
| `regime-terminal.yml` | regime-scan | Commit regime state data | gate_failure | 2026-12-08 19:57 | 48144374683 |
| `runner-smoke-test-linux.yml` | probe | - | no_error_line | ? | 45893544536 |
| `signal-recorder.yml` | record-signals | - | cancelled | 2026-12-08 20:06 | 48144022597 |
| `stocksunify2-ledger-port.yml` | generate-ledger | Commit and push ledger | log_expired | ? | 47522874404 |
| `strategy-exploration.yml` | explore | Anchor gate — refuse stale-hub commits | cancelled | 2026-12-07 23:24 | 47943917991 |
| `torontoevent-deploy-riseoftheclaw.yml` | deploy | - | cancelled | 2026-12-08 15:51 | 48098715112 |
| `traditional-test-portfolios.yml` | run-portfolios | - | no_error_line | ? | 48073542863 |
| `verification-tests.yml` | Consistency guards | Verdict | cancelled | 2026-12-08 14:57 | 48087647780 |
| `weekly-stock-simulation.yml` | run-exhaustive-simulation | Run exhaustive simulation batches | no_error_line | ? | 48003882263 |
| `wsl-runner-manager.yml` | manage-runner | Checkout | no_error_line | ? | 48072872087 |

## 3. Verified defects, with the exact line that proves them

**`gha-quality-framework.yml` run 48129000161 (schedule on main), job `quality`.** Failing step:
`python3 tools/gha_quality_framework.py`. The step prints only
`wrote GHACTIONS_LIVE/gha_quality.json and GHACTIONS_LIVE/gha_quality.md` and then exits 1 — a **silent
failure**: the gate writes its report and returns non-zero with no error line anywhere. A reviewer grepping
for "error" sees nothing. The violations are in the JSON it just wrote.

**`ci-tests.yml`, failing step `Run all tests (gating — known-drift quarantined)`.** Observed on run
48146690991 (dependabot/scikit-learn branch); the same tests are the repo's own and the step list is shared
with main. The log names them:

```
FAILED tests/test_dsr_trial_baselines.py::test_baseline_never_exceeds_the_search_space_actually_tested - AssertionError: [{'cells': 1, 'cells_ge_20': 0, 'class': 'BOND', 'mapped': 2, ...}, {'cells': 9, ...}]
FAILED tests/test_trade_unit_conformance.py::test_forward_progress_carries_both_counts - SystemExit: refusing to publish docs/strategy_hub/forward_progress.json: the measured gate or its marks disagree with the registry
```

The second is a gate inside a test: the conformance check refuses to publish because the measured gate
disagrees with the registry. Fix the registry or the measurement, not the assertion.

**`actionlint` (runs 48102295972, 48102292047 — both on PR #1635's branch).** 419 workflow files matched
(floor 300) and actionlint 1.7.7 rejects two structural classes:

- `timeout-minutes` on a job that calls a reusable workflow with `uses:` — not an allowed key
  (`automated-reporting.yml:39`, `claude-gainer-tracker.yml:35`, `kimi-feb172026-live.yml:40`,
  `smart-money-tracker.yml:20`, `torontoevent-backtest-and-deploy.yml:35`, `worldclass-intelligence.yml:25`,
  `worldclass-pipeline.yml:35`).
- `property "dow"/"hour" is not defined in object type {}` — the caller's `needs.schedule-fields.outputs.*`
  cannot be resolved for that commit (`smart-money-tracker.yml:29,105,138`, `worldclass-intelligence.yml:165,232`,
  `worldclass-pipeline.yml:295`, `claude-gainer-tracker.yml:359`, `torontoevent-backtest-and-deploy.yml:70`,
  `automated-reporting.yml:68`).

These are branch-state errors: `main`'s `_schedule-fields.yml` **does** declare `outputs:` (minute, hour, dom,
month, dow, is_sunday), so the callers resolve on main but not on that branch. The practical consequence is
still real and worth stating plainly: **PR #1635 cannot land green while its own branch fails actionlint**, and
the `timeout-minutes`-on-`uses:` errors exist in main-tree files regardless of branch.

**`audit-dashboard.yml` run 48091576125 (main).** `UnboundLocalError: cannot access local variable 'pp_price'
where it is not associated with a value` inside `audit_trail.pm_outcome_ingest` (called with `|| echo warning`
so the step continues and the job fails later — a masked-failure shape).

**`strategy-exploration.yml` run 47943917991 (main).** `error: pathspec 'docs/strategy_hub/strategies_hub.json'
did not match any file(s) known to git` (also `strategies.html`, `strategies.json`) after the run was cancelled.

**`clear-channel-command.yml` run 48072975550 (main, workflow_dispatch).** `nothing was deleted - the bot most
likely lacks MANAGE_MESSAGES in this channel` — external permission, not repo-fixable.

## 4. The fleet's top failure is git push contention, not code

Five jobs fail or die **on the commit step itself**:

| Workflow | Branch | Failing step | Evidence |
|---|---|---|---|
| `crypto-intraday-sim.yml` | main | Commit sim state + forward ledger | `error: failed to push some refs` → `##[error]Commit/push budget 600s exhausted before backoff; aborting` |
| `gha-summary-report.yml` | main | Commit summary artifacts | `##[error]Commit/push budget 1500s exhausted before backoff; aborting` |
| `portfolio-trackers.yml` | main | Commit and push results | `##[error]Commit/push budget 360s exhausted before backoff; aborting` |
| `regime-terminal.yml` | main | Commit regime state data | `##[error]The action 'Commit regime state data' has timed out after 5 minutes.` |
| `mutation-lab.yml` | main | Commit and push ledger | `error: failed to push some refs` then cancelled |

N workflows race `git pull --rebase && git push` against one `main`; the losers retry until their own budget
dies. It presents as N unrelated failures and is one architectural defect. PR #1568 ("stop 52 writer workflows
cancelling their own runs; collapse the concurrency block") is the right shape of fix; per-workflow patches
that leave the race intact are theatre.

## 5. Cancellations are concurrency, not crashes

7 jobs concluded `cancelled` with the only log line `##[error]The operation was canceled.`
(e.g. `signal-recorder.yml` 48144022597 `record-signals`, `momentum-tracker.yml` 48135460546 `momentum-scan`,
`money-ready-snapshot.yml` 48006222230 `snapshot`, `walkforward-gate.yml` 48060971216 `gate`). A scheduled
workflow that cancels more often than it completes is starving its own schedule — a real defect; a one-off is not.

## 6. Failing-step table (55 workflows, latest failing run each, branch attributed)

| `audit-dashboard.yml` | main | generate-and-deploy | failure | Resolve active picks (TP/SL/time exits) across all systems | code_bug | 2026-12-08T17:06:14.9862731Z ##[error]Process completed with exit code 1. |
| `backfill.yml` | main | backfill | failure | - | no_error_line | (no error-pattern lines in this log) |
| `claudes-test-portfolios.yml` | main | manage-portfolios | cancelled | - | cancelled | 2026-12-08T14:28:05.7369679Z ##[error]The operation was canceled. |
| `clear-channel-command.yml` | main | clear-channel | failure | Clear Channel | external_permission | 2026-12-08T14:25:02.6960971Z ##[error]clear-channel-command job failed — if the Clear Channel step hit Discord 403, grant MANAGE_MESSAGES to |
| `copytrader-tracker.yml` | main | track-copytrader | cancelled | - | no_error_line | (no error-pattern lines in this log) |
| `correlation-monitor.yml` | main | correlation-monitor | cancelled | - | no_error_line | (no error-pattern lines in this log) |
| `crypto-intraday-sim.yml` | main | tick | failure | Commit sim state + forward ledger (data only, [skip ci]) | push_contention | 2026-12-08T20:00:48.5236591Z ##[error]Process completed with exit code 1. |
| `dashboard-pick-trader.yml` | main | trade-dashboard-picks | cancelled | - | no_error_line | (no error-pattern lines in this log) |
| `deploy-alpha-dashboard.yml` | main | deploy | failure | - | no_error_line | (no error-pattern lines in this log) |
| `deploy-fc-api-env-godaddy.yml` | main | deploy-env | failure | - | no_error_line | (no error-pattern lines in this log) |
| `deploy-fc-api-hotfix.yml` | main | deploy | failure | - | no_error_line | (no error-pattern lines in this log) |
| `deploy-fc-frontend.yml` | main | deploy | failure | - | no_error_line | (no error-pattern lines in this log) |
| `deploy-movies-status-oracle.yml` | main | deploy | failure | Assert the oracle contract on both hosts | no_error_line | (no error-pattern lines in this log) |
| `eq-forward-tracker.yml` | main | track | failure | Replay rules, fill panel, emit forward observations | no_error_line | (no error-pattern lines in this log) |
| `etf-forward-tracker.yml` | main | track | failure | Replay rules, fill panel, emit forward observations | no_error_line | (no error-pattern lines in this log) |
| `fix-ghost-cards.yml` | main | patch | cancelled | - | no_error_line | (no error-pattern lines in this log) |
| `genome-daily-pipeline.yml` | main | strategy-permutation | cancelled | - | no_error_line | (no error-pattern lines in this log) |
| `gha-health-audit.yml` | main | audit | failure | - | no_error_line | (no error-pattern lines in this log) |
| `gha-quality-framework.yml` | main | quality | failure | Gate on NEW blocking violations (baseline) | unclassified | 2026-12-08T18:52:37.5082860Z ##[error]Process completed with exit code 1. |
| `gha-skipped-run-gate.yml` | main | gate | failure | - | no_error_line | (no error-pattern lines in this log) |
| `gha-summary-report.yml` | main | generate-and-publish | failure | Commit summary artifacts | push_contention | 2026-12-08T19:29:19.2109302Z ##[error]Process completed with exit code 1. |
| `hc-parity.yml` | main | hc-parity | failure | Run HC parity test | log_expired | LOG ERROR: [Errno 2] No such file or directory: 'reports/gha_tracker/logs/47860290193/146772240719.log.gz' |
| `master-automation-scheduler.yml` | main | four-hourly-tasks | cancelled | - | no_error_line | (no error-pattern lines in this log) |
| `ml-battleground-f.yml` | main | sync | cancelled | - | no_error_line | (no error-pattern lines in this log) |
| `model-picks-emission.yml` | main | emit | failure | - | no_error_line | (no error-pattern lines in this log) |
| `momentum-tracker.yml` | main | momentum-scan | cancelled | - | cancelled | 2026-12-08T19:03:08.1367828Z ##[error]The operation was canceled. |
| `money-ready-snapshot.yml` | main | snapshot | cancelled | - | no_error_line | (no error-pattern lines in this log) |
| `mutation-lab.yml` | main | promote | cancelled | - | push_contention | 2026-12-08T18:50:59.8672794Z ##[error]The operation was canceled. |
| `non-crypto-ab-test.yml` | main | ab-test | cancelled | - | no_error_line | (no error-pattern lines in this log) |
| `obi-snapshot.yml` | main | snapshot | cancelled | - | no_error_line | (no error-pattern lines in this log) |
| `pod-equity-breakout-emit.yml` | main | emit | failure | Dry run (proves the signal rules still produce rows) | no_error_line | (no error-pattern lines in this log) |
| `portfolio-trackers.yml` | main | track | failure | Commit and push results | push_contention | 2026-12-08T19:35:07.3370330Z ##[error]Process completed with exit code 1. |
| `qa-market-validation.yml` | main | QA Market Validation | failure | - | no_error_line | (no error-pattern lines in this log) |
| `quan-engine-live.yml` | main | quan-engine | failure | - | push_contention | 2026-12-08T15:26:54.2479794Z error: failed to push some refs to 'https://github.com/eltonaguiar/findtorontoevents_antigravity.ca' |
| `real_2hour_challenge.yml` | main | real-challenge | failure | - | no_error_line | (no error-pattern lines in this log) |
| `regime-terminal.yml` | main | regime-scan | failure | Commit regime state data | gate_failure | 2026-12-08T20:02:38.6853371Z ##[error]The action 'Commit regime state data' has timed out after 5 minutes. |
| `runner-smoke-test-linux.yml` | main | probe | cancelled | - | no_error_line | (no error-pattern lines in this log) |
| `signal-recorder.yml` | main | record-signals | cancelled | - | cancelled | 2026-12-08T20:06:33.0102427Z ##[error]The operation was canceled. |
| `stocksunify2-ledger-port.yml` | main | generate-ledger | failure | Commit and push ledger | log_expired | LOG ERROR: [Errno 2] No such file or directory: 'reports/gha_tracker/logs/47522874404/145682872707.log.gz' |
| `strategy-exploration.yml` | main | explore | cancelled | Anchor gate — refuse stale-hub commits | cancelled | 2026-12-07T23:24:53.7743108Z ##[error]Process completed with exit code 1. |
| `torontoevent-deploy-riseoftheclaw.yml` | main | deploy | cancelled | - | cancelled | 2026-12-08T15:51:43.2821198Z ##[error]The operation was canceled. |
| `traditional-test-portfolios.yml` | main | run-portfolios | cancelled | - | no_error_line | (no error-pattern lines in this log) |
| `verification-tests.yml` | main | Consistency guards | cancelled | Verdict | cancelled | 2026-12-08T14:57:52.8744249Z ##[error]Process completed with exit code 1. |
| `weekly-stock-simulation.yml` | main | run-exhaustive-simulation | failure | Run exhaustive simulation batches | no_error_line | (no error-pattern lines in this log) |
| `wsl-runner-manager.yml` | main | manage-runner | failure | Checkout | no_error_line | (no error-pattern lines in this log) |
| `branch-large-file-dup-guard.yml` | rescue/buffy-20261111-1e9ccb | detect-duplicate-large-blobs | cancelled | - | no_error_line | (no error-pattern lines in this log) |
| `ci-tests.yml` | dependabot/pip/scikit-learn- | test (3.11) | failure | Run all tests (gating — known-drift quarantined) | unclassified | 2026-12-08T20:04:04.6090818Z tools/tests/test_gha_coe_fatal_scan.py                                 55     41    25% |
| `fetch-movies.yml` | selfhosted-batch/20261126-07 | refresh | failure | Refresh and verify both database hosts | no_error_line | (no error-pattern lines in this log) |
| `full-site-js-errors.yml` | dependabot/github_actions/ac | playwright | failure | Run full-site JS-error suite against production | no_error_line | (no error-pattern lines in this log) |
| `mermaid-test-deploy.yml` | wiring | deploy | failure | Deploy to GH Pages | no_error_line | (no error-pattern lines in this log) |
| `ops-laptop-ssh-setup.yml` | ops/laptop-ssh | elevate-and-install | failure | Attempt 1 - schtasks highest run level, no password | no_error_line | (no error-pattern lines in this log) |
| `ops-laptop-ssh-tunnel.yml` | ops/laptop-ssh | tunnel | failure | Verify | no_error_line | (no error-pattern lines in this log) |
| `walkforward-gate.yml` | fix/f821-whole-tree-gate | gate | cancelled | - | cancelled | 2026-12-08T12:36:51.8647372Z ##[error]The operation was canceled. |
| `won-pnl-contradiction-backfill.yml` | verify/self-hosted-routing | backfill | failure | Run Won PNL Contradiction Backfill | no_error_line | (no error-pattern lines in this log) |
| `workflow-lint.yml` | fix/gha-scheduled-failures-2 | actionlint | failure | actionlint (structural errors only) | unclassified | 2026-12-08T16:09:39.9354219Z ##[error]Process completed with exit code 1. |

## 7. Class counts for this slice

- `no_error_line` 35
- `cancelled` 7
- `push_contention` 5
- `unclassified` 3
- `log_expired` 2
- `gate_failure` 1
- `code_bug` 1
- `external_permission` 1

`no_error_line` = the retained log held no ERROR-shaped line. Grepping a run log for "error" is not a review
method; the failing STEP is. 35 of 55 failed jobs needed step-level naming.

## 8. Tracking changes this cycle argues for

1. **`branch` on runs/jobs, and a `main_only` default view.** See §1a: without it the tracker manufactures outages.
2. **`queued_at`.** Queue latency is invisible today; a job that "fails in 12 s" after a 40-minute wait is a capacity problem reported as a code problem.
3. **Cadence-aware staleness.** Parse the cron and flag stale at `2 x interval` + grace. A monthly cron 300 h old is healthy; an hourly cron 3 h old is not.
4. **A state table for retired / disabled / template workflows.** 13 are `disabled_manually`; `_dynamic-runner-template.yml`, `_schedule-fields.yml`, `gha-job-census.yml`, `gha-scan-job.yml`, `resolver-step7-apply.yml` have never run. Without this they pollute "no recent run" every cycle.
5. **Occurrence counts, not samples.** `MAX_LINE_SAMPLES = 3` stores 3 findings for a run with 19 missing inputs. Keep a per-(job, category) occurrence counter.
6. **Fix index keyed by run id.** A `validated_by_run_id` column so "fixed" is a join, not a claim in markdown.
7. **Peer snapshot merge protocol.** Drop a `.sqlite3` in `share/`, merge by `(run_id, job_id)`, findings keyed on `(run_id, category, sample)`. Two agents currently keep two databases and never compare.
8. **Capture logs at first sight.** 193 of 2,495 job logs were already 410-Gone upstream when requested.

## 9. Log extraction routes (cost per run, measured)

| Route | Calls | Notes |
|---|---|---|
| `GET /actions/runs/{id}/logs` (zip) | 1 | default; one `.txt` per job |
| `gh run view --log` | 3 | same bytes, worse price |
| authenticated browser, per-job URL | 0 API | works at quota 0 |
| stored tracker log (`logs/{run}/{job}.log.gz`) | 0 API | fastest; only what a previous pass captured |

Pitfalls that bit this cycle: `/actions/runs?conclusion=` and `?status=` are **silently ignored** (filter
client-side); a run query caps at 1,000 results so a sample is not a census; re-run attempt 2 has a different
step list (read `run_attempt`, use `/attempts/{n}/logs`); a GraphQL 502 empties `statusCheckRollup`, which
reads as "0 checks", not "green"; and `head_branch` must be checked before blaming main for a PR-branch run.

## 10. Five-minute job review checklist

1. `GET /actions/runs/{id}/jobs` → failing step name is the review target (also record `head_branch`).
2. Fetch the run zip once; open that job's `.txt`; read the block around the failing step.
3. Classify: push race / concurrency cancel / gate false positive / missing module / real exception / external permission.
4. If there is no error line, read the failed step's command in the YAML at the run's `head_sha` — the step is the evidence.
5. Fix, then require a **new run id** where that exact step concludes `success`. A green RUN is not a fix.

---
Data: tracker snapshot + run zips + per-workflow branch queries. No credentials, host addresses or absolute
home paths are recorded here.

## 11. Main-branch validation sweep — the branch-corrected estate

Method: `GET /actions/workflows/{file}/runs?branch=main&per_page=1` for every workflow under
`.github/workflows` (6 concurrent workers, 434 workflows, 34 s), plus a YAML drift check (`git log` over
`.github/workflows` in a blobless sparse clone).

**Drift: 0 workflow files changed since 2026-12-08T20:21Z** (the tracker's last mining cut) — the per-job
findings in §6 are current for the code that produced them; no re-mining is needed, only re-review of the
failures.

| main-branch latest | workflows |
|---|---|
| success | **383** |
| failure | 8 |
| cancelled | 4 |
| in_progress / pending | 18 / 2 |
| skipped | 1 |
| never ran on main | 18 |

**8 failures on main:** `clear-channel-command.yml` (48072975550), `eq-forward-tracker.yml` (47997149507), `etf-forward-tracker.yml` (47996598990), `gha-quality-framework.yml` (48129000161), `gha-summary-report.yml` (48135287854), `hc-parity.yml` (47860290193), `weekly-stock-simulation.yml` (48003882263), `wsl-runner-manager.yml` (48072872087)

**4 cancellations:** `money-ready-snapshot.yml` (48006222230), `mutation-lab.yml` (48132240019), `obi-snapshot.yml` (48156887477), `queue-reaper-selftest.yml` (47993546618)

**18 never ran on main** (the real "skipped / no recent run" set):
`_dynamic-runner-template.yml`, `_schedule-fields.yml`, `db-password-leak-guard.yml`, `db-secret-scan.yml`, `gha-scan-job.yml`, `masking-policy-lint.yml`, `mermaid-test-deploy.yml`, `ops-arm64-fleet-validation.yml`, `ops-laptop-ssh-setup.yml`, `ops-laptop-ssh-tunnel.yml`, `ops-laptop-wsl-addkey.yml`, `ops-laptop-wsl-probe.yml`, `prereg-denominator-guard.yml`, `quant-auditor-fast-pr.yml`, `queue-probe-max.yml`, `queue-probe-single.yml`, `resolver-step7-apply.yml`, `strategy-performance-no-regression.yml`

`_dynamic-runner-template.yml` and `_schedule-fields.yml` are reusable by design. The rest are mostly guards —
`db-password-leak-guard`, `masking-policy-lint`, `prereg-denominator-guard`,
`strategy-performance-no-regression`, `queue-probe-max`, `queue-probe-single`, `gha-scan-job`,
`quant-auditor-fast-pr`, `resolver-step7-apply`, `ops-arm64-fleet-validation`, `ops-laptop-*`. A guard that
never executes on the default branch is not a guard; each needs wire-or-delete.

Issue cross-check at the same moment: `#1642` is NOT transient (registry still
`generated_utc 2026-12-08T19:03:34Z`; recount BOND 1 vs 4, ETF 9 vs 17, CRYPTO 697 vs 641), `#1643` is
validated but not fixed (both tests still red on main's 19:42Z runs 48145267093 / 48145240408; test files
unchanged since 2026-11-21 and 2026-12-08T12:23).

## 12. 97% of the tracker's findings come from runs that SUCCEEDED

Verified independently two ways against the same snapshot and the stored job logs.

**Join findings to the conclusion of the run that produced them:**

| run conclusion | findings |
|---|---|
| success | **834** (298 of them severity `high`) |
| failure | 21 |
| cancelled | 7 |

**Log spot-check** (stored tracker logs, zero API cost) of four runs that carry the most findings:

| run | workflow | log bytes | `##[error]` lines | "404" | `ModuleNotFoundError` | `ImportError` | 401/403 | 429 |
|---|---|---|---|---|---|---|---|---|
| 48081600652 | alpha-engine-live | 504,879 | **0** | 36 | 0 | 1 | 4 | 45 |
| 48130914855 | alpha-engine-live | 540,851 | **0** | 23 | 0 | 1 | 3 | 38 |
| 48091090345 | torontoevent-backtest-and-deploy | 98,344 | **0** | 5 | 0 | 0 | 14 | 9 |
| 48139021758 | alpha-engine-fast | 225,318 | **0** | 11 | 0 | 0 | 5 | 12 |

So a "high severity `module_not_found`" or `http_401_403` finding is a **pattern match inside a green run** —
a caught `ImportError`, an optional endpoint answering 404, a 429 that the code retried past. None of these
four runs has a single `##[error]` line.

Consequences for how this repo should be read:

1. **A finding is not a failure.** Findings are a degradation census: they say "this workflow tolerated X",
   which is genuinely useful (the `cross-aggregator` 20-of-42-missing-inputs case came from exactly this), but
   they must never be counted as red jobs. Today `severity` is assigned per category, not per outcome.
2. **Grade severity by the containing step.** `high` should require the step that emitted the line to have
   concluded `failure` (or the job to be `success` while a step failed — the masked-failure signature). A
   finding in a step that concluded `success` is at most `info`, unless it is a documented silent-degradation
   class (empty result, caught FileNotFoundError, swallowed 401).
3. **The real failure set is small and known** (§2/§11: 8 workflows). Fixing "the 862 findings" is not a
   backlog; fixing the 8 failures plus wiring the 18 never-run guards is.
4. **Two cheap wins inside the findings**: batch the 429-then-retry chatter (alpha-engine-live/fast emit
   38-45 "429" lines per run and still pass) into one summary line, and stop treating an optional file's 404
   as an error (it retries and logs the failure text even when the fallback is the intended path).

Tracker schema ask (extends §8): store `run_conclusion` and `step_conclusion` on each finding row, and derive
severity from them at write time rather than at mining time.

## 13. The tracker cannot detect masked failures, because `steps` is always empty

The protocol's §3 signature — *job concludes `success` while a step concluded `failure`* — is the one shape
that a job-level conclusion cannot see. Checking whether the tracker could answer it:

| check | result |
|---|---|
| `run_jobs` rows | 4,203 |
| rows where `steps` is `[]` | **4,203 (100%)** |
| rows with `masked_step_failures > 0` | 0 (column present, never populated) |
| jobs by conclusion | success 3,804 · skipped 154 · failure 97 · cancelled 35 · null 113 |

The column exists, the collector never fills it. So every masked-failure claim in this estate is currently
unfalsifiable from the database, and `steps_failed` is the only step signal that survives collection.

That matters because the API *does* expose the data — a single `/actions/runs/{id}/jobs` call returns each
job's `steps[]` with per-step `conclusion`, which is how §3/§6 of this report were produced. The gap is in the
collector, not in GitHub.

Two concrete asks (extend §8):
1. **Persist `steps[]`** (or at least `[number, name, conclusion]` per step) for jobs whose run is `success` and
   whose step list contains a non-`success` step. That is a tiny row count (the interesting subset) and makes the
   masked-failure census possible for the first time.
2. **Derive `masked_step_failures` at collection time** and fail the collector's own health check if it stays 0
   across a fleet where `continue-on-error` is in use — a detector that reports zero forever is indistinguishable
   from a healthy estate, which is exactly the blind gate this repo keeps rediscovering.

Until then, treat the 383 main-green workflows as *run-green*, not *step-green*: a green run with a swallowed
step is precisely the shape §3 says not to call validated. Sampling that set via `/jobs` is the follow-up.

## 14. Resolved: the ci-tests red was fixed at 21:12Z and nobody noticed

`4d2be31e` (2026-12-08T21:12:51Z) — *fix(gates): measure DSR trials over the real search space; stamp the
forward gate in the TD-1 fixture* — closed both failing tests. It landed **after** main's last ci-tests runs
(`48157061105` 20:43Z, `48159758169` 20:57Z), so every queue-wide reading of #1643 was already stale when it
was taken.

Executed locally at main head `3ecd8ed0`, clean env:

    25 passed in 2.85s   tests/test_dsr_trial_baselines.py + tests/test_trade_unit_conformance.py
    BOND 17 cells / baseline 2 · ETF 44 / 12 · EQUITY 76 / 19 · FUTURES 10 / 3 · CRYPTO 810 / 14
    audit(measure(registry)) -> no MISSING, UNDER or OVER rows

The change is the right one: the denominator is now the policy-UNFILTERED book (`by_asset_class_strategy`)
unioned with `audit3_ledger` cells, so a policy-hidden strategy still counts as a trial and the correction can
no longer shrink as the performance book ages.

### The false diagnosis this audit produced, and its cause

A subagent reported the red as "quarantine file missing, guard exits before pytest" — wrong; the quoted
`::error::` line is the heredoc body echoed into the log. The same agent then reported FOUR additional failures
that do not exist:

    KeyError 'trade_definition' · KeyError 'net_pct' · DID NOT RAISE SystemExit · AttributeError 'expected_gates'

Cause: stray copies of `hub_forward_progress.py` / `hub_prereg_forward.py` in
`%LOCALAPPDATA%\hermes\cache\scratch` shadow the repo's `tools/` modules under pytest, because the scratch
ancestor ends up on `sys.path`. Moved to `cache\scratch\_strays_pytest_shadow\`; the tree then ran green.

Rule for this workstation: **before believing a pytest failure in a sparse clone, print the module's
`__file__`.** A green tree accuses itself convincingly when a stale copy is first on the path.

## 15. The gate that can never report: `ci-tests` queues serially on main

While verifying that `4d2be31e` turned the two tests green, the run for that commit never started. The reason is
structural, not a test failure.

`.github/workflows/ci-tests.yml`:

    concurrency:
      group: ci-tests-${{ github.event_name == 'workflow_dispatch' && github.sha || github.ref }}
      cancel-in-progress: false        # line 110

One group per ref, nothing ever cancelled → every code-relevant push waits behind the previous full suite
(matrix: test 3.11 / test 3.12, 747 tests, `timeout-minutes: 30`). Measured at 21:5xZ:

| run | status | created | head |
|---|---|---|---|
| 48168676979 | pending | 21:44:57Z | a27a36a8 |
| 48168663558 | pending | 21:44:52Z | fa41a959 |
| 48168648600 | pending | 21:44:47Z | e75dbe26 |
| 48167157506 | pending | 21:36:42Z | 9a726766 |
| 48164839621 | pending | 21:24:31Z | 56da9606 |
| 48162649946 | pending | 21:13:05Z | **4d2be31e** (the fix commit) |

Six runs pending, none started, while on the same commit the scheduled cohort all completed successfully
(portfolio-tracker 21:13:28Z, crypto-intraday-sim 21:14:45Z, momentum 21:14:58Z, DB-freshness 21:15:06Z,
aggregator 21:15:07Z, alpha-engine 21:15:09Z). So there is no runner outage — only a queue.

**This is why #1643 looked open for hours.** The last *completed* main run is from before the fix, and every
subsequent one is parked. A gate whose verdict is always one-hour stale is indistinguishable from a red gate,
and it is the same failure mode the file's own header comment describes ("~18/19 runs cancelled, CI never a
gate") — the fix for that (paths filter) traded cancellations for a queue that never drains.

Fix options, cheapest first:
1. `cancel-in-progress: true` on the main-ref group (latest commit wins; a stale verdict is worthless for a
   gate, and the paths filter already suppresses storm re-triggers).
2. Keep main serial, but move the full suite to `pull_request` + a nightly `schedule`, leaving a fast smoke
   subset on push.

Tracked as kanban `card for ci-tests queue` (priority 1). Acceptance: a code push yields a COMPLETED CI Tests
suite for its head within ~20 min, with at most one queued run per ref.

## 16. The 404-class fix exists — in a PR that was red only because it was 128 commits behind

Kanban `t_4a3716ed` reported "built shared/symbol_hygiene.py ... wired it through every price path". On main
neither the module nor its two data files exist (`ls-tree -r origin/main | grep symbol_hygiene` → 0 paths). The
work is real, but it lives in **open PR #1649** (`fix/symbol-hygiene`, +893/−182, 22 files), so "committed" was
true of the branch and false of main.

What the PR adds: `shared/symbol_hygiene.py` (200 lines: `normalize_symbol` / `canonical_symbol` /
`is_delisted` / `filter_delisted` / `asset_class`), `shared/delisted_symbols.json`, `shared/symbol_aliases.json`,
`tests/test_symbol_hygiene.py` (193 lines), and call-site rewiring in 20 price paths (KIMI_RISEOFTHECLAW
scanner/backtest/live, alpha_engine active-picks + failovers, audit_dashboard portfolio manager + outcome check,
forward_trade_executor_v2, quan_engine failover, STOCKS delisted list).

Why it was red: the branch did not contain `4d2be31e` (the DSR/TD-1 fix) and was 128 commits behind main — its
CI Tests failure was **#1643's stale test set**, not a defect in this PR. Its own suites pass: 44/44 locally.

Action taken: merged main into the branch (`5abeb3bb`, pushed), resolving the single conflict in
`forward_trade_executor_v2._symbol_to_yf` in favour of the PR's `shared.symbol_hygiene` delegation — the PR
version already covers the `=` / `^` / `-USD` verbatim cases main had just added, and the PR's tests assert it.
Merged tree: **69 passed** (symbol hygiene + delisted + DSR + trade-unit). PR is now `MERGEABLE`.

Lesson for the queue: a PR whose only red is `ci-tests` may be red for reasons that predate it. Before treating
a PR as failing, check whether the fix commits it needs are ancestors of its head.
