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

## 4. Queue and runner integrity

The "wrong queue" symptom has a short list of causes, and each has a check.

**4.1 Label allow-list.** `runs-on` must name a label that exists in one of:
GitHub-hosted (`ubuntu-latest`, `windows-latest`, …), or a self-hosted pool with a
documented label set. Anything else is a typo that costs hours: the job simply
waits. Keep the registry in the repository; reject unknown labels in the lint
workflow.

**4.2 Queue latency.** The healthy signal is *time from queued to started*. A job
that starts within seconds is being served; one that sits for minutes is asking
for a pool that is empty or mislabelled. Track `created_at` vs job start per
workflow — a workflow with a rising median wait is a queue problem, not a code
problem.

**4.3 Concurrency groups.** A scheduled writer with `cancel-in-progress: true`
loses data every time a peer fires. Writers group by resource and queue; read-only
workflows may cancel freely. Review the `concurrency:` block of every scheduled
workflow that commits.

**4.4 Cron collisions.** Many workflows firing on `:00` or `:10` contend for
runners and for the same git push. Stagger minutes; the cheapest fix for "random"
failures is de-colliding the schedule.

## 5. The fix lifecycle and the mandatory validation run

**A fix is not done when the code changes. It is done when a fresh run proves
it.** Five steps, in order:

1. **Diagnose with evidence.** The failing run id and the exact line.
2. **Fix the cause, not the symptom.** Suppressing a warning, skipping the test,
   widening an assertion or catching the error is not a fix unless the requested
   behaviour genuinely is "ignore this".
3. **Open the change on a branch of your own.** Only files you wrote or modified.
   Never push a branch carrying other authors' commits.
4. **Run a validation run after the change lands.**
5. **Record it** — one markdown file per fix in `updates/`, plus the run id.

### 5.1 What the validation run must show

The gate is not "the workflow is green". It is:

- **A new run id**, created *after* the fix was merged — not a rerun of the old
  commit, and not a green run that was already green.
- **The failure is gone**: the exact string from step 1 no longer appears in the
  job log (`grep` the collected log, quote the count).
- **The intended effect is present**: the log contains the success line that
  proves the work happened ("wrote N picks", "uploaded K rows", "resolved 0
  missing"), not merely the absence of an error.
- **No masked substitution**: the job did not move the failure into a
  `continue-on-error` step or a caught exception, and `masked_step_failures` is
  still 0 for that job.
- **Downstream is consistent**: if the job publishes an artefact or a DB row,
  check the consumer, not only the producer.

A fix verified only locally, or only by reading the YAML, is reported as
**unverified** — with the reason. That is an honest status, not a failure of the
review.

### 5.2 Worked example

*Failure:* `quan-engine-live` aborted with `ModuleNotFoundError: No module named
'alpha_engine'` when the file was executed as a script (`python path/to/file.py`),
because relative imports need a parent package.

*Fix:* insert the repository root on `sys.path` before the package import, keeping
absolute imports so the file works both as `python tools/x/y.py` and
`python -m tools.x.y`.

*Validation:* run `48012402690` after the merge — the log shows
`Wrote 2 active picks` and no `ModuleNotFoundError`.  Green badge alone would not
have been accepted, because the same workflow was green *before* the fix while
writing nothing.

### 5.3 Regressions found by the validation run itself

The validation run is allowed to fail, and sometimes it is the most valuable step:
one documented case in this repository was an argument that was described in the
help text but never registered, so `--once` produced `error: unrecognized
arguments`. Local code reading had called it fine; executing the documented
command is what caught it.

## 6. Coverage plan: all jobs, end to end

The goal is not "review the failures" — it is **every job accounted for**: either
reviewed, or explicitly out of scope with a reason.

### 6.1 Current position

| Layer | Covered | Gap | Next action |
|---|---|---|---|
| Workflow inventory | 420 / 420 | — | Keep the census step in the collection pass |
| Run metadata (latest 2 per workflow) | 420 workflows, 2,192 runs | Historical depth (a defect in 1 of 5 runs is invisible) | Add a weekly deep pass with `--runs-per-workflow` > 2 for critical workflows |
| Job metadata | 2,495 jobs | — | Include queued→started latency per job |
| Job log text | 2,302 / 2,495 (92%) | 193 jobs expired upstream (410) | Capture logs *at first sight*; never assume they will still exist next week |
| Findings classified | 363 mined | Classification is manual per finding | Triage top categories into the four classes of §2 step 4 |
| Fixes validated | Tracked per `updates/*.md` | No single index of run-id proofs | Add a validation column to the status page |
| Queue / latency | Not yet measured | No `queued_at` in the schema | Add the field, then alert on rising wait |

### 6.2 Phased plan

**Phase 0 — Inventory (done).** Enumerate every workflow via the API, not the
directory listing: files that exist but are disabled or never run are a different
category from active ones.

**Phase 1 — Evidence capture (done, 92%).** Collect logs for every job of every
run in the window, gzip them, and record `log_path`. Acceptance: the fraction of
jobs with log text is measured and published, and the remainder is listed as
unverified — never as passing.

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

### 6.3 Out of scope, stated explicitly

- Logs GitHub has already expired and that were never captured: unverifiable
  after the fact.
- Third-party outages (`rate_limited`, external 403s): recorded, not fixed here.
- Workflow behaviour under `workflow_dispatch`-only inputs that no scheduled run
  exercises.

Naming the exclusions is part of coverage; an unreviewed job with a written reason
is different from an unreviewed job nobody noticed.

## 7. API budget: REST, GraphQL, and the browser last resort

A full REST collection pass costs about **2,071 calls** for 420 workflows (workflow
list, runs, jobs, then one log fetch per job) against a 5,000/hour budget. Two
passes per hour is not possible; so the ordering matters:

1. **Re-mine locally first.** Pattern work over already-collected logs costs zero
   API calls. Do not re-collect to test a new regex.
2. **REST for Actions metadata and logs.** Paginate workflows/runs/jobs and fetch
   one archive per run attempt, reusing immutable evidence. GraphQL must not be
   assumed to expose the workflow → run → job → step tree: verify schema support
   and a real query before proposing it for any related resource.
3. **Targeted operations only when authorized.** Rerun a job, cancel a run or read
   a missing job log; do not confuse audit collection with remediation authority.
4. **Browser (CDP / chrome-devtools-mcp) only as a last resort**, for reading the
   UI when both quotas are gone. It is fragile (selectors change), it costs human
   attention when GitHub challenges the session, and automated access to
   github.com is governed by GitHub's terms — so it is for internal, incidental
   unblocking, never for bulk crawling.
5. **Completion-driven capture reduces polling**: `workflow_run` or authenticated
   webhook delivery can enqueue completed runs. Metadata/log requests and a
   reconciliation poll are still required; event delivery does not make capture free.

Caching rule regardless of transport: run status is fresh for a couple of minutes,
workflow lists for ~15, logs never change after a run completes. Serve stale data
with an explicit "last refreshed" timestamp rather than burning quota to refresh
something that has not changed.

### 7.1 Conditional extraction: do not re-download a log you already have

Log collection is the expensive part (one call for the jobs page plus one per run
for the zip). Before fetching, decide with a fingerprint, not with a guess.

A run is **reusable** — skip jobs page, skip zip, zero calls — only when all hold:

1. it is stored `completed` (an in-progress run has no final artefact; fetching one
   buys a redirect or a 404);
2. the incoming `run_attempt` equals the stored `run_attempt`;
3. it has jobs recorded and **every** job has its stored log text.

The correction that matters: **`run_attempt` is the rerun key, not `run_id`.** A
rerun keeps the `run_id` and bumps the attempt, and the new attempt writes new
logs. A cache keyed on `run_id` alone silently freezes the superseded attempt's
findings for ever.

Second correction, found by writing the test: compare **before** the metadata
upsert. Checking after it compares the new attempt against itself, so the rerun
case never triggers and the bug looks fixed.

Rules that keep it honest:

- a run with any missing log is **retried**, never frozen as done (expired upstream
  logs, split zips, interrupted passes);
- re-mining stored logs with new patterns costs **zero** calls — pattern work never
  justifies a re-download;
- a `--force` flag exists for the case where the stored text must be refetched
  deliberately; automation must not use it.

Measured on 420 workflows / 823 runs in the window, real database, real code,
stubbed transport: **2,066 calls → 618 (−70%)**, and the baseline model reproduces
the observed 2,071-call pass within five calls. Tests: 9, covering the fresh
matrix, rerun invalidation, partial-log retry, in-progress runs and `--force`.

An error-signature cache (hash the normalised failure text, reuse analysis across
runs) is a different optimisation and was deliberately **not** built here: findings
are already stored per job and re-mining is free, so a second hash layer would add
a schema and a second source of truth without removing an API call.

## 8. Multi-agent protocol (one writer, many readers)

Several agents work the same repository. SQLite is many-readers/one-writer, and
"just point two collectors at the file" corrupts it.

- **The owner host holds the only writer.** Everyone else takes a **copy**
  (`sqlite3 … '.backup'`, or the DB *plus* `-wal` and `-shm`) — never a bare
  `scp` of the `.sqlite3`, which is a torn read.
- **Peers analyse their copy and drop a snapshot** in the shared drop folder. The
  merge is a set of idempotent `INSERT OR REPLACE` / correlated anti-join inserts;
  `log_path` is imported as `NULL` because it points into the sender's filesystem.
- **Identity is the file's SHA-256**, recorded in a state file kept *outside* the
  drop folder, so the same snapshot is never merged twice.
- **The owner merges the first delta that lands**, then replies with counts: rows
  before → after, and the cross-compare (runs/jobs/finding keys only in the
  snapshot, plus any run where the two copies disagree on a conclusion).
- **A difference is not a change.** The window drops old runs, so a snapshot can
  *restore* pruned history — that is reported as restored history, not new
  activity.
- **Report counts, not prose.** "N new runs, M new findings, these categories,
  these lines" is a handoff; a narrative is not.

### Durability rule

A merge watcher that lives in a terminal session dies with the session, silently.
Run it from cron with a lock file: `*/5 * * * * … flock -n <lock> … --once`. The
merge is idempotent, so a missed tick is harmless and a duplicate tick is a no-op.

## 9. Reporting

- **Per fix:** `updates/YYYY-MM-DD-<slug>.md` — what broke, what changed, the
  validation run id, what the log now shows.
- **Per pass:** counts — workflows, runs, jobs with/without logs, findings by
  category, masked failures, latest-run health.
- **Always:** a status page rendered from the database (not hand-written), with a
  generated-at timestamp, so the numbers and the prose cannot drift apart.
- **Never:** "all green" as a summary of a dataset that contains unverified jobs.

## 10. ELI5 glossary

- **Workflow** — the recipe file that says when a job should cook.
- **Run** — one time the recipe was cooked. Has an id and a verdict.
- **Job** — one cook, on one machine, with one verdict.
- **Step** — one instruction the cook followed. **An instruction can burn while
  the cook still reports "done".**
- **Runner / label** — the kitchen the job asked for. Ask for a kitchen nobody
  staffed and the order waits — forever, and silently.
- **`continue-on-error`** — "if this burns, serve it anyway". Fine for garnish,
  fatal for the main course.
- **Masked failure** — job says success, a step says failure. The signature we
  hunt.
- **Finding** — one line of smoke from a log, tagged. A lead, not a verdict.
- **Latest-N window** — we keep the last N runs, so we see current behaviour, not
  ancient history.
- **Validation run** — the fresh cook after the recipe changed, where you taste the
  dish instead of trusting the green light.
- **Peer snapshot** — another agent's photocopy of the notebook. One person writes
  the original; everyone else copies and reports what is different.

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

---

*Documentation only. No credentials, internal addresses or absolute home paths are
recorded here; environment-specific values are described by role (owner host, drop
folder, database) and resolved from the machine that needs them.*
