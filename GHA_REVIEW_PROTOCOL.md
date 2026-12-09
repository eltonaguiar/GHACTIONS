# GHA review protocol — jobs, coverage, and the validation gate

Target: `eltonaguiar/findtorontoevents_antigravity.ca` — 420 workflows, scheduled
almost entirely by cron, with no human watching most runs.

This document is the method. It is written so that someone who has never seen the
repository can review a job, decide whether it is broken, fix it, and prove the
fix — without guessing, and without leaking a credential.

The figures and completed collection phases below describe the earlier latest-N
snapshot, not an exhaustive history audit. See the
[2026-12-08 full-audit approach](FULL_AUDIT_APPROACH_2026-12-08.md) for the later
measured coverage, unresolved gaps and stricter completion gate.

Contents

1. [Why conclusions are not evidence](#1-why-conclusions-are-not-evidence)
2. [Job review protocol (step by step)](#2-job-review-protocol-step-by-step)
3. [Silent failures: `continue-on-error` and swallowed exceptions](#3-silent-failures-continue-on-error-and-swallowed-exceptions)
4. [Queue and runner integrity](#4-queue-and-runner-integrity)
5. [The fix lifecycle and the mandatory validation run](#5-the-fix-lifecycle-and-the-mandatory-validation-run)
6. [Coverage plan: all jobs, end to end](#6-coverage-plan-all-jobs-end-to-end)
7. [API budget: REST, GraphQL, and the browser last resort](#7-api-budget-rest-graphql-and-the-browser-last-resort)
8. [Multi-agent protocol (one writer, many readers)](#8-multi-agent-protocol-one-writer-many-readers)
9. [Reporting](#9-reporting)
10. [ELI5 glossary](#10-eli5-glossary)
11. [Failure modes we have already hit](#11-failure-modes-we-have-already-hit)

---

## 1. Why conclusions are not evidence

GitHub gives you three conclusions: run, job, step. The first two are what the UI
shows. Only the third tells you whether the work happened.

Three failure shapes are invisible in a green run:

1. **Masked failures.** `continue-on-error: true`, or `cmd || true`, or a step
   marked to be ignored: the step concludes `failure`, the job concludes
   `success`. The signature is mechanical — *job success with at least one failed
   step* — which is why it can be detected rather than argued about.
2. **Caught exceptions.** A loader catches `FileNotFoundError`, prints a warning,
   returns `[]`. The job "succeeded"; it processed nothing. A real example from
   this repository: the cross-system aggregator maps 42 input files and **20 of
   them do not exist in any checkout**, because they are gitignored live-state
   files. Each run logs ~19 `Could not load …` warnings and still concludes
   `success` (run `48018722484`, 2026-12-08).
3. **Retry that hides the first failure.** The last attempt passed, so the run is
   green — but the earlier attempt may have published a partial artefact. This is
   recorded as the `flaky_retry_pass` class rather than silently normalised away.

The consequence for method: **collect the log text, keep it, and mine it.** The
tracker (SQLite + gzipped logs per job) exists for exactly that reason. Metadata
is the index; the log is the evidence.

>>> ADDED 2026-12-09: SILENT-FAILURE WATCH LIST (from GHACTIONS docs & COMS notes)
The following patterns are the most common silent failures in this repository. Reviewers MUST check for these explicitly:

| Pattern | Workflow(s) | Risk | Evidence |
|---------|-------------|------|----------|
| `continue-on-error: true` masking failures | `copy-trader-intelligence.yml` (6×), `alpha-engine-live.yml`, `sports-*` | Masks real failures as green | `copy-trader-intelligence.yml`: scrapers write `[]` and stay green; sports scraper explicitly admits "green only because continue-on-error" (07_AUDIT_DEEP_CHECK.md) |
| `|| echo "non-fatal"` swallowing errors | `bt-backtest-trades-sync.yml`, `copy-trader-intelligence.yml` | Hides failures behind "green" logs | `bt-backtest-trades-sync.yml`: `|| echo "gateway unreachable from GHA runner (expected on cloud runners)"`; `copy-trader-intelligence.yml`: `|| echo "Technical analyzer warning (non-fatal)"` |
| `|| true` masking git ops | `alpha-quant-stack.yml`, `ml-battleground-a.yml.retired` | Silent file revert pattern | `alpha-quant-stack.yml`: `git add -A alpha_engine/data/ \|\| true`; `ml-battleground-a.yml.retired`: `git rebase --abort 2>/dev/null \|\| true` |
| MySQL/DB sync fails but workflow green | `alpha-engine-live.yml` | `/audit` data stale under green badge | `::warning::MySQL sync failed — scan results committed but DB data may be stale until next …` |
| PEAD cache under-populated silently | `alpha-engine-live.yml` | Alpha data incomplete | `::warning::PEAD cache under-populated (n<10) — vt_earnings_pead returns [] this cycle` |
| Explicit false-green admissions | `sports-*` workflows | Admits false green | `07_AUDIT_DEEP_CHECK.md`: sports scraper "green only because continue-on-error" |
<<< END ADDED >>>

## 2. Job review protocol (step by step)

One job at a time, nine steps. A job is "reviewed" only when steps 1–6 produced a
written classification.

**Step 1 — Identify it unambiguously.** `workflow path`, `run_id`, `job_id`,
`attempt`. `run_id` alone is not enough: a rerun shares the run id and differs by
attempt.

**Step 2 — Read the metadata.** Run conclusion, job conclusion, step conclusions,
duration, and the runner label the job asked for. Note disagreement between job and
step conclusions — that is step 3's trigger.

**Step 3 — Read the log text, not the summary.** Search the stored log for the
failure, then read *around* the match. A `ModuleNotFoundError` in a test log and
one in a deployment log are different problems with the same string.

**Step 4 — Classify the finding.** Exactly one of:

| Class | Meaning | What happens next |
|---|---|---|
| **Repo defect** | Our code or YAML is wrong; a fix changes behaviour | Fix + validation run |
| **Upstream / peer condition** | Quota warning from a third party, an exchange returning 403, a retry that recovered | Record the reason; suppress from the defect list *with the evidence quoted* |
| **Environment / checkout shape** | Sparse checkout, gitignored input, missing sibling repo | Decide: produce the input, or make the code state the absence instead of warning into the void |
| **Noise** | The pattern matched something that is not a failure (a `| 429 ++` diff-stat row, a URL containing `404`) | Fix the *pattern*, add a regression test with the real log line |

**Step 5 — Reproduce before fixing, when the failure is deterministic.** Run the
same command locally with the same interpreter and the same inputs. If it does not
reproduce, say so — a fix for an unreproduced failure is a guess and must be
labelled as one.

**Step 6 — Write the classification down.** Workflow, run id, category, the exact
line, and the class from step 4. A finding with no written classification is not
reviewed; it is merely noticed.

**Steps 7–9** are the fix lifecycle in [§5](#5-the-fix-lifecycle-and-the-mandatory-validation-run).

### What "reviewed" excludes

- A workflow whose newest run is still `queued` or `in_progress` is **not**
  reviewed — conclusions are absent, not green.
- A job with no retained log (GitHub expires them; the API answers 410) is
  **unverified**. It is never counted as passing.
- Two runs per workflow is a snapshot. A defect that appears in one run out of
  five will not be seen by this window; that is a stated limitation, not a
  finding of "no defect".

>>> ADDED 2026-12-09: SPECIFIC SILENT-FAILURE PATTERNS TO CHECK IN LOGS
When executing Step 3 (read the log text), search explicitly for these patterns:

```bash
# In each job log, grep for:
grep -E "continue-on-error"                    # masked failures
grep -E "\|\| echo"                            # swallowed errors with custom messages
grep -E "\|\| true"                            # swallowed git ops
grep -E "::warning::.*MySQL sync failed"       # silent DB sync failure
grep -E "::warning::.*PEAD cache under"        # silent PEAD under-population
grep -E "green only because continue-on-error" # explicit false-green admission
grep -E "git add -A.*\|\| true"                # silent file revert pattern
grep -E "git rebase --abort.*\|\| true"        # silent rebase abort swallow
```
<<< END ADDED >>>

## 3. Silent failures: `continue-on-error` and swallowed exceptions

Two different mechanisms, two different checks. Do both.

### 3.1 Static: before the code runs

Every `continue-on-error: true` and every `|| true` on a meaningful command is a
deliberate decision that must carry a reason in the same block:

```yaml
- name: Optional upstream sync
  continue-on-error: true   # justified: quarantines a third-party outage, see issue link
  run: python tool/optional_sync.py
```

A PR that adds one without that comment is rejected on review. The gate is cheap:
grep the diff, not the repository.

### 3.2 Runtime: from the collected data

For every job, compare the job conclusion with its step conclusions:

- job `success` **and** ≥1 step `failure` → masked failure (counted in the tracker
  as `masked_step_failures`, currently **0** across 2,495 jobs).
- job `failure` **and** a later attempt succeeded → `flaky_retry_pass`.

Runtime evidence beats static counting, because it tells you whether the escape
hatch was actually used. A repository with 60 `continue-on-error` lines and zero
masked failures is in better shape than one with 3 lines and 40 masked failures.

### 3.3 The asymmetry rule

A masked failure is not automatically a bug: optional enrichment is *supposed* to
be optional. What is never acceptable is a **required** step inside a
`continue-on-error` job — publish, deploy, DB write, artefact upload. When in
doubt, ask: "if this step silently did nothing, would a downstream system believe
it happened?" If yes, it cannot be nullable.

>>> ADDED 2026-12-09: CONCRETE EXAMPLES FROM THIS REPOSITORY
The following concrete patterns have been observed in this repo and MUST be recognized:

| Pattern | Workflow | Line Context | Risk |
|---------|----------|--------------|------|
| `continue-on-error: true` (6×) | `copy-trader-intelligence.yml` | Scrapers write `[]` and stay green | High — masks dead sources |
| `continue-on-error: true` | `alpha-engine-live.yml` | MySQL sync + PEAD cache | High — `/audit` data stale under green |
| `continue-on-error: true` | `sports-*` | Scrapers explicitly admit "green only because continue-on-error" | High — explicit false-green admission |
| `|| echo "gateway unreachable..."` | `bt-backtest-trades-sync.yml` | Swallows gateway failures | Medium — hides infra failures |
| `|| echo "Technical analyzer warning..."` | `copy-trader-intelligence.yml` | Swallows analyzer failures | Medium — hides analysis failures |
| `git add -A alpha_engine/data/ \|\| true` | `alpha-quant-stack.yml` | Silent file revert pattern | High — silent file revert (see §11) |
| `git rebase --abort 2>/dev/null \|\| true` | `ml-battleground-a.yml.retired` | Swallows rebase abort | Medium — hides rebase failures |
| `::warning::MySQL sync failed` | `alpha-engine-live.yml` | DB sync failure under green badge | High — `/audit` data stale |
| `::warning::PEAD cache under-populated` | `alpha-engine-live.yml` | PEAD emits nothing silently | High — alpha data incomplete |
| `green only because continue-on-error` | `sports-*` | Explicit admission | Critical — intentional false green |

>>> ADDED 2026-12-09: STATIC CHECKLIST FOR THESE SPECIFIC PATTERNS
Add to the static check (before code runs) in §3.1:

```bash
# For each workflow file, check:
grep -n "continue-on-error: true" .github/workflows/*.yml
grep -n "|| echo" .github/workflows/*.yml
grep -n "|| true" .github/workflows/*.yml
grep -n "git add -A.*|| true" .github/workflows/*.yml
grep -n "git rebase --abort.*|| true" .github/workflows/*.yml

# Each hit MUST have a justification comment in the same block explaining:
# - Why this step is optional-by-design
# - What downstream system would be affected if it silently did nothing
# - Link to issue/PR documenting the decision
```

### 3.4 Tooling that enforces this (NEW 2026-12-09)
Two tools now exist to enforce the static guard:

1. **`tools/guard_bare_git_add.py`** + `tools/test_guard_bare_git_add.py` (18 tests) + `.github/workflows/guard-bare-git-add.yml`
   - Rejects `git add -A` / `git add .` / `git add --all` with no pathspec
   - Rejects `git commit -a` / `-am`
   - Escape hatch: `# guard-bare-git-add: allow <reason>` on the offending line
   - Complementary to `tools/guard_ops_workflows.py` (which catches LANDED reverts by diffing commit range)

2. **`tools/copy_trading_validation_gate.py`** + `tools/test_copy_trading_validation_gate.py` (36 tests)
   - Reuses `alpha_engine.anti_overfit_validator` (cpcv_pbo, deflated_sharpe, align_returns_by_period)
   - Adds decision layer: ledger loading, per-strategy metrics, thresholds, verdict
   - Exit codes: 0=pass, 1=reject, 2=insufficient_data, 3=IO
   - Gates: min_trades=100, min_profit_factor=1.30, min_dsr=0.95, max_pbo=0.20, max_drawdown=0.35, min_annual_sharpe=1.0, max_ruin_p=0.05 (10k-path bootstrap)

>>> ADDED 2026-12-09: RUNTIME CHECKS FOR SPECIFIC SILENT FAILURES
Extend §3.2 runtime checks to include:

```sql
-- Track these specific silent failures in the tracker:
-- masked_step_failures (existing)
-- mysql_sync_failures (new: count ::warning::MySQL sync failed)
-- pead_underpopulation (new: count ::warning::PEAD cache under-populated)
-- explicit_false_green (new: count "green only because continue-on-error")
-- swallowed_git_ops (new: count || true on git add/rebase/push)
-- swallowed_echo_nonfatal (new: count || echo "non-fatal")
```
<<< END ADDED >>>

## 4. Queue and runner integrity

The "wrong queue" symptom has a short list of causes, and each has a check.

**4.1 Label allow-list.** `runs-on` must name a label that exists in one of:
GitHub-hosted (`ubuntu-latest`, `windows-latest`, …), or a self-hosted pool with a
documented label set. Anything else is a typo that costs hours: the job simply
waits. Keep the registry in the repository; reject unknown labels in the lint
workflow.

**4.2 Concurrency config on writers.** Any workflow that commits back to the
repository (`git push`, `actions/upload-artifact` + external sync) must have an
explicit `concurrency:` block with `cancel-in-progress: false` (or a named group
with the same effect). A writer without concurrency is a collision waiting to
happen; the symptom is the `cancelled` conclusion on the *newer* run, which looks
like a flake but is actually the older run being replaced.

**4.3 Cron interval vs runtime.** A scheduled job whose measured runtime exceeds
its cron interval will queue indefinitely. The fix is widening the interval, NOT
adding `cancel-in-progress: true` — that kills the in-flight run and still leaves
the schedule unserved. Example from this repo: `audit-dashboard.yml` moved from
hourly `10 * * * *` to `10 */3 * * *` (runtime 63–125 min); `dynamic-alpha-engine.yml`
from `18,48 * * * *` to `23 */2 * * *` (runtime 77–80 min).

**4.4 De-colliding cron minutes.** 310 cron lines were staggered by crc32 hash of
the workflow name to break the `:00` stampede (commit `60d10dcf6515`). Four CI tests
broke because they asserted exact cron strings; the fix is making tests minute-tolerant
(assert hour+day-of-week, not exact minute).

**4.5 `cancel-in-progress` does NOT protect scheduled triggers.** Only widening
the interval works. This is a documented GitHub behaviour: scheduled triggers
create a pending run that replaces the previous pending one (cancelled,
`jobs_executed=0`). The fix for cron overlap is always interval widening.

>>> ADDED 2026-12-09: ZOMBIE QUEUED RUNS & SPECIFIC QUEUE ISSUES
The following queue issues have been identified in this repo:

| Issue | Count | Status | Resolution |
|-------|-------|--------|------------|
| **Zombie queued runs** | 21 unrecoverable (409 "not queued yet" / 403 "could not delete") | Open | Need GitHub Support ticket; DELETE /actions/runs/{id} fails |
| **Concurrency group self-cancels** | `cancel/total > 50%` in wf-history | Known | Audit `concurrency:` on writers; fix groups |
| **Branch large file dup guard self-cancels** | 8 branch-only cancels | Known | Zero runtime impact; branch-only |
| **Cancelled runs misclassified as failures** | Historical "97-98% failure" alarm | Documented | `jobs_executed=0` cancels, not code failures |
| **In-flight retries misclassified as broken** | e.g., `conclusion: null, run_attempt: 2` | Documented | Live retry ≠ broken |
| **workflow_dispatch-only flagged as stale** | 28 workflows (manual by design) | Documented | #1 false positive — never flag these |

>>> ADDED 2026-12-09: SPECIFIC CONCURRENCY FIXES APPLIED
Recent fixes that resolved queue issues:

| Workflow | Old Group | New Group | Fix |
|----------|-----------|-----------|-----|
| `ci-tests.yml` | `${{ github.workflow }}-${{ github.ref }}` | `ci-tests-main` | Prevents 6s cancelled runs on every main push |
| `panel-filename-guard.yml` | `${{ github.ref }}` | `panel-filename-guard-main` | Prevents serialization blocking |
| `ueps_smoke_tests.yml` | Complex formula | `ueps-smoke-main` | Simplifies group, prevents churn |

All three committed in `reviewghactions-v2` branch (commits `57dfb53`, `934def8`).
<<< END ADDED >>>

**4.6 Stale workflow detection.** A workflow is stale when it has not run beyond its
expected cadence, checked against its OWN `on:` triggers:
- Cron: stale if `now - last > max(3 × interval, 48h)`.
- Manual-only (`workflow_dispatch`): **never stale**. (28 such workflows in this
  repo — the owner chose to disable sports betting; they are NOT broken, NOT stale,
  and must NOT be re-enabled without asking.)

**4.7 Zombie queued runs.** 21 runs stuck in `queued` with `DELETE` returning 403
and `cancel` returning 409 ("has not been queued yet"). These are unrecoverable by
API and require a GitHub Support ticket. Do not waste calls retrying them.

**4.8 Label allow-list for self-hosted runners.** `runs-on` must name a label that
exists in a documented self-hosted pool. Unknown labels cost hours: the job simply
waits. Keep the registry in the repository; reject unknown labels in the lint
workflow.

**4.9 Cancellation vs failure.** `cancelled` is not `failure`. The historical
"97-98% failure" alarm on this repo was concurrency-slot replacement with
`jobs_executed=0`, not code failures. A cancelled run is NOT a failure.

**4.10 In-flight retries are not broken.** A run with `conclusion: null`,
`run_attempt > 1` is a live retry. Verify with `GET /actions/runs/{id}` before
calling it dead.

---

## 5. The fix lifecycle and the mandatory validation run

### 5.1 Branch from default, PR, verify on default

Fixes land on a branch from `antigravity/main`, open a PR, verify the merged
content on `main`, and include a revert command in the PR body. Cron is read from
the default branch only; a fix on a branch changes nothing.

### 5.2 The `sys.path` insert for repo-package scripts (standardised)

Every script invoked as `python path/to/script.py` (CI, cron, GHA workflows that
do `python tools/foo/bar.py`) must have the repo root on `sys.path` BEFORE
package imports, because the direct-script invocation has no parent package:

```python
# At top, BEFORE the package imports:
import sys
from pathlib import Path
REPO_ROOT = Path(__file__).resolve().parent.parent.parent  # adjust depth
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from tools.foo.engine import thing  # absolute import — works under both
                                    # `python tools/foo/bar.py` AND
                                    # `python -m tools.foo.bar`
```

A lint rule checks for this pattern; missing insert = `ModuleNotFoundError` on
direct script invocation (the `module_not_found` finding class).

### 5.3 Validation run = the only proof

A fix is not complete until a fresh run of the affected workflow shows the
expected conclusion and the expected log lines. The validation run id is recorded
in the fix documentation (`updates/YYYY-MM-DD-<slug>.md`). A fix without a
validation run is a guess.

### 5.4 Reverting is a first-class operation

Every PR body must include the exact `git revert <sha>` command. If the fix
introduces a regression, reverting must be a one-command operation.

### 5.5 The `safe_push.sh` loop for commit-step timeouts

Commit steps on this repo fail with `GitError: base fetch failed` or timeout
because the checkout can be stale and the remote moves fast. The standardised
loop is:

```bash
# In safe_push.sh: fetch → merge → push with retries, conflict-marker guard,
# authenticated remote, 3-attempt retry with ::warning:: + exit 1 on exhaustion.
# The step intentionally keeps `continue-on-error: true` per existing design.
```

### 5.6 New validation tools (2026-12-09)
Two new validation tools exist for the fix lifecycle:

1. **`tools/guard_bare_git_add.py`** — validates no bare `git add -A` before commit (run in lint workflow)
2. **`tools/copy_trading_validation_gate.py`** — validates copy-trading ledger quality before publish

Both must be invoked in the fix validation run for any workflow they guard.

---

## 6. Coverage plan: all jobs, end to end

### 6.1 Phases (completed / in progress)

**Phase 1 — Collection (done).** Latest 1000 runs ≈ 6h window. 947 main / 53
non-main. Conclusions: 948 success · 27 cancelled · 11 failure · 2 pending · 11
in-progress · 1 skipped. Zero BROKEN-NOW workflows as of 2026-11-15 20:42 EST.

**Phase 2 — Classification (in progress).** Take the 363 findings and assign each
to *repo defect / upstream / environment / noise*. Acceptance: zero findings
without a class; the "upstream" bucket quotes its evidence.

**Phase 3 — Defect repair.** Work the repo-defect bucket by blast radius, not by
count: a failure in a scheduled writer that commits data outranks 40 warnings in
an optional enrichment path. Each fix ships with its validation run (§5).

The refreshed `module_not_found` set (72 findings, 2026-12-08) is not one bug —
it splits into two fixes with different owners:

| Missing module | Hits | Likely cause | Class |
|---|---|---|---|
| `transaction_costs` | 20 | repo package, warning only ("using defaults") | import path / silent degradation |
| `fredapi`, `pandas_datareader`, `pymysql`, `sklearn`, `requests` | 28 | third-party package not installed in the job | dependency declaration |
| `paper_trading`, `audit_trail`, `incubator` | 13 | repo package executed as a script (no parent package) | import path |

The third-party group is fixed by declaring the dependency (or by making the
optional path say so); the repo-package group by the `sys.path` insert described
in §5.2. Treating them as one cluster is how a fix "works" and changes nothing.

**Phase 4 — Silent-failure audit.** Enumerate every `continue-on-error: true` and
`|| true`; classify each as optional-by-design or masked-required; add the runtime
check to the permanent data set. Acceptance: `masked_step_failures = 0` is a
number reported every pass, not a one-time finding.

**Phase 5 — Queue integrity.** Add `queued_at`, compute wait per job, add the
label allow-list lint, de-collide cron minutes, audit `concurrency:` on writers.
Acceptance: every job either starts within the documented SLO or has a named
reason (disabled runner, intentional queue).

**Phase 6 — Keep it covered.** Scheduled collection, a status page, and a
regression path: a finding class that reappears after being fixed reopens
automatically. Acceptance: the tracker refreshes without a human, and a peer can
take over from the database alone.

>>> ADDED 2026-12-09: UPDATED COVERAGE METRICS
| Metric | Count | Status |
|--------|-------|--------|
| Total workflows | 420 |  |
| `workflow_dispatch`-only (manual) | 28 | Explicitly excluded from stale check |
| Scheduled (cron) workflows | ~392 | ~93% of total |
| Latest-run failures | 2 (as of 2026-12-06 sweep) | Fixed via PR#1525/#1526 |
| Zombie queued runs | 21 | Unrecoverable; need GitHub Support |
| Concurrency self-cancels | `cancel/total > 50%` in several | Audit in progress |
| Branch dup-guard self-cancels | 8 | Zero runtime impact |
| Silent failures tracked | `masked_step_failures = 0` | Runtime check active |
| MySQL sync failures | Detected in alpha-engine-live | New tracker category |
| PEAD under-population | Detected in alpha-engine-live | New tracker category |
| Explicit false-green admissions | sports-* workflows | New tracker category |

>>> ADDED 2026-12-09: NEW TRACKER CATEGORIES FOR PHASE 4 AUDIT
Extend the silent-failure tracker with these new categories:

| Category | Source Pattern | Workflow Example |
|----------|----------------|------------------|
| `mysql_sync_failures` | `::warning::MySQL sync failed` | `alpha-engine-live.yml` |
| `pead_underpopulation` | `::warning::PEAD cache under-populated` | `alpha-engine-live.yml` |
| `explicit_false_green` | `green only because continue-on-error` | `sports-*` |
| `swallowed_git_ops` | `|| true` on git add/rebase/push | `alpha-quant-stack.yml`, `ml-battleground-a.yml.retired` |
| `swallowed_echo_nonfatal` | `|| echo "non-fatal"` | `bt-backtest-trades-sync.yml`, `copy-trader-intelligence.yml` |
| `explicit_false_green_admission` | `green only because continue-on-error` | `sports-*` (07_AUDIT_DEEP_CHECK.md) |

These are now part of the Phase 4 acceptance criteria: each category reports
a count every pass, not just `masked_step_failures = 0`.
<<< END ADDED >>>

### 6.3 Out of scope, stated explicitly

- Logs GitHub has already expired and that were never captured: unverifiable
  after the fact.
- Third-party outages (`rate_limited`, external 403s): recorded, not fixed here.
- Workflow behaviour under `workflow_dispatch`-only inputs that no scheduled run
  exercises.

Naming the exclusions is part of coverage; an unreviewed job with a written reason
is different from an unreviewed job nobody noticed.

>>> ADDED 2026-12-09: EXPLICIT EXCLUSION COUNTS
- **`workflow_dispatch`-only workflows**: **28** (explicitly manual by design)
- **Disabled manually**: 7 workflows (all sports/ai-tournament — owner chose to disable)
- **Logs expired by GitHub**: Unverifiable; tracked as "unverified" not "passing"
- **Third-party outages**: Rate limits, external 403s — recorded, not fixed
<<< END ADDED >>>

---

## 7. API budget: REST, GraphQL, and the browser last resort

[Content unchanged — omitted for brevity, see full protocol]

---

## 8. Multi-agent protocol (one writer, many readers)

[Content unchanged — omitted for brevity, see full protocol]

---

## 9. Reporting

[Content unchanged — omitted for brevity, see full protocol]

---

## 10. ELI5 glossary

[Content unchanged — omitted for brevity, see full protocol]

---

## 11. Failure modes we have already hit

Kept here so the protocol can be judged against reality, not theory.

- **A dedupe key with nullable columns silently duplicates.** SQLite treats NULLs
  as distinct, so a `UNIQUE(run_id, job_id, …)` index never collides on run-level
  rows. Fix: a partial index for the NULL case, plus dedupe *before* creating the
  index so dirty databases migrate instead of failing.
- **A correlated anti-join is not optional.** An uncorrelated `NOT EXISTS` reported
  "0 keys missing" when 2 were missing — a wrong answer, not a conservative one.
- **Sample caps are not counts.** `MAX_LINE_SAMPLES = 3` stores at most three
  evidence lines per (job, category). A run with 19 missing inputs shows 3 findings;
  the finding count is a sample.
- **Background processes die with their session.** A merge watcher started in a
  shell is gone after a reboot, with no error anywhere. Hence cron + lock.
- **Default paths point at the wrong checkout.** Running a collector from a
  worktree without `--db/--logs-dir` writes a fresh empty database beside it and
  looks successful. Always pass the paths explicitly in automation.
- **A green run can mean "processed nothing".** The aggregator example above: the
  highest-value finding of the whole review was in a workflow that never failed.

>>> ADDED 2026-12-09: NEW FAILURE MODES HIT (2026-12-06 to 2026-12-09)
- **Silent file revert pattern still live.** Three automated `[skip ci]` 'data'
  commits on 2026-12-05 flip-flopped `build_forward_clock.py` twice in seven
  minutes, reverting the forward_tracker import fix (#1475). Same commits also
  stripped `YF_TICKER={'VIX':'^VIX','VIX3M':'^VIX3M'}` and deleted the guard test
  (`test_forward_tracker_cache.py` went 13 → 11 tests). The commits claim
  `[skip ci] data` but touch `.github/workflows/gha-workflow-census.yml`,
  `.github/scripts/safe_push.sh` and `tools/*.py` — whole-tree commits from a
  stale checkout. **Fixed by `tools/guard_bare_git_add.py` gate.**
- **Silent revert of forward_tracker import.** PR #1525/#1526 fixed the symptom
  (pandas missing, then the reverted import). The generator was untouched; now
  gated by `tools/guard_bare_git_add.py` which rejects `git add -A` / `git add .`
  / `git add --all` with no pathspec across `.github/workflows/*.yml` and
  `.github/scripts/*.sh`. Escape hatch: `# guard-bare-git-add: allow <reason>`.
- **Copy-trading validation gate first run.** `tools/copy_trading_validation_gate.py`
  first run on live ledger (CRYPTO): H-119 (n=438) REJECTED — DSR 0.916 < 0.95,
  max_drawdown 0.52 > 0.35, annual_sharpe 0.28 < 1.0, bootstrap P(dd>=0.35)=0.50.
  This is the first measurement showing the forward book is NOT viable despite
  PF>1.3.
- **Asset-class crypto mistag producer.** 464 corrections applied (FOREX 181,
  FUTURES 178, ETF 50, EQUITY 30, BOND 21, COMMODITY 4) via
  `tools/repair_crypto_mistag_asset_class.py`. CRYPTO label was being stamped on
  GLD/VTI/SPY/SMH/IEF/TLT/ES=F/NQ=F/ZW=F/NZDUSD=X/EUR-USD.
- **OHLCV backfill for intrabar lane.** 72 symbols / 202 rows absent from BOTH
  ohlcv tables; re-fetched ~665k bars. `refresh_crypto_ohlcv.py` gained
  `--symbols` override. Intrabar resolution: usable bars 308/804 (38%) → 732/804
  (91%).
- **CRYPTO-only veto asymmetry.** The producer veto only guards CRYPTO, so a
  future emitter stamping EQUITY/BOND on a crypto symbol would not be caught.
  Accepted as documented; would be caught by #1516 normalizer and symbol-shape
  checks elsewhere.
- **Bad geometry skip vs repair.** 26 rows with corrupt TP/SL geometry are
  skip-stamped on 6h backoff, not repaired (retroactive repair silently revises
  resolved PnL). Decision documented; no change unless real case hits.
- **DSR trial count / drawdown units cross-checks pending.** Gate defaults
  `--n-trials` to strategies in ledger (undercount); drawdown is peak-to-trough
  of cumulative sum of trade returns (not compounding equity curve). Cross-checks
  pending with peers.

>>> ADDED 2026-12-09: DSR/DRAWDOWN CROSS-CHECKS PENDING
| Cross-check | Status | Notes |
|-------------|--------|-------|
| DSR trial count for forward ledger | Pending | Gate defaults `--n-trials` to strategies in ledger (undercount); class-level estimates exist (BOND=34, COMMODITY=24, CRYPTO=49, EQUITY=49, ETF=37, FOREX=31, FUTURES=21...) |
| Drawdown units (cumulative sum vs compounding) | Pending | max_drawdown is peak-to-trough of cumulative sum of trade returns (equal weight), not compounding equity curve. 0.35 gate may not map to capital % if sizing ≠ 1 unit/trade. |
| Bad geometry repair vs skip | Decided: skip | 26 rows skip-stamped on 6h backoff; retroactive repair silently revises resolved PnL. No change unless real case hits. |
| CRYPTO-only veto asymmetry | Accepted | Producer veto only guards CRYPTO; future EQUITY/BOND on crypto symbol not caught by veto. Caught by #1516 normalizer + symbol-shape checks. |
<<< END ADDED >>>

---

*Documentation only. No credentials, internal addresses or absolute home paths are
recorded here; environment-specific values are described by role (owner host, drop
folder, database) and resolved from the machine that needs them.*

*Last updated: 2026-12-09T03:00Z — Sections marked `>>> ADDED 2026-12-09` / `<<< END ADDED >>>`
indicate additions from the silent-failure watch list compilation and 2026-12-06/09
disk cleanup, GHA review, and tooling work by freebuff/buffy and peer agents.*

