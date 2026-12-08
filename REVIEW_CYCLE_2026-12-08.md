# Review cycle 2026-12-08 — what was done, what was learned, what to change

Target: `eltonaguiar/findtorontoevents_antigravity.ca` (442 files under
`.github/workflows/` on `main`: 421 `*.yml`, of which 2 are `_`-prefixed
templates, plus 15 `*.yml.disabled` and 6 `*.yml.retired`/`.draft`). Cut-off of the numbers below:
**2026-12-08T20:21Z** (tracker `last_run`), API probes between 20:55Z and 21:03Z.

This is a cycle log, not a rewrite of the method. The method lives in
[GHA_REVIEW_PROTOCOL.md](GHA_REVIEW_PROTOCOL.md); the one-screen procedure that
came out of this cycle is [JOB_REVIEW_5_MIN.md](JOB_REVIEW_5_MIN.md).

**Sibling documents.** Two other write-ups landed on `main` the same day and are
not superseded here — read them alongside this one:
[FULL_AUDIT_APPROACH_2026-12-08.md](FULL_AUDIT_APPROACH_2026-12-08.md) (coverage
denominator: 421 YAML paths, 3,317 readable logs, 886 missing) and
[TRACKING_AND_LOG_EXTRACTION.md](TRACKING_AND_LOG_EXTRACTION.md) (reviewed-flag
columns, dedupe key, log layout, API budgeting, alerting).
A third, [REVIEW_CYCLE_2026-12-08_EVIDENCE.md](REVIEW_CYCLE_2026-12-08_EVIDENCE.md), holds the
measurement log behind this one: the 434-workflow `branch=main` census (383 green / 8 red / 4 cancelled / 18
never-ran, **zero YAML drift** since the 20:21Z cut), the finding that **834 of 862 tracker findings sit in runs
that succeeded**, the empty `steps[]` column that makes masked failures undetectable, and the ci-tests queue
starvation measurement. Where this document
gives a different number, it is the same measurement taken at a different scope,
and the scope is named:

- `startup_failure`: 8 runs in the 2026-12-07T19:11–19:24Z window (the incident),
  **32 repository-wide** (§3.2) — the incident is one night, the class is not.
- workflow files: 421 `*.yml` on `main`, plus 15 `*.yml.disabled` and 6
  `*.yml.retired`/`.draft` that are not workflows (§2).
- `TRACKING_AND_LOG_EXTRACTION.md` item 2 (a `UNIQUE` dedupe key so a recurring
  failure keeps one row **with a count**) and §4.4 here are the same defect seen
  from two sides: dedupe without an `occurrences` column loses the count.

Every number here came from a command in [§6](#6-reproduce) or from the tracker
snapshot named there. Where a claim that circulated this cycle did **not**
survive measurement, it is marked **[correction]** and the measured shape is
given instead — a wrong rule repeated in a doc is worse than no rule.

Contents

1. [Method actually used](#1-method-actually-used)
2. [Cycle census](#2-cycle-census)
3. [Discoveries worth keeping](#3-discoveries-worth-keeping)
4. [Tracking improvements to build](#4-tracking-improvements-to-build)
5. [What this cycle did not settle](#5-what-this-cycle-did-not-settle)
6. [Reproduce](#6-reproduce)

---

## 1. Method actually used

The loop was: **snapshot the tracker → per-workflow newest conclusion → per-job
failing step → run-zip evidence → fix → verification run**. Six moves, each one
producing something the next move can check.

### 1.1 Snapshot, then vote

The tracker database (SQLite index + gzipped per-job logs) is the shared truth.
Copy it — never open another agent's file for writing:

```bash
sqlite3 reports/gha_tracker/gha_job_tracker.sqlite3 ".backup /tmp/gha_snapshot.sqlite3"
```

Newest run per workflow, and its conclusion — the first honest census:

```bash
sqlite3 /tmp/gha_snapshot.sqlite3 <<'SQL'
WITH latest AS (
  SELECT r.path, r.run_id, r.conclusion, r.created_at, r.attempt,
         ROW_NUMBER() OVER (PARTITION BY r.path ORDER BY r.run_id DESC) rn
  FROM runs r)
SELECT COALESCE(conclusion,'(none)') AS conclusion, COUNT(*)
FROM latest WHERE rn=1 GROUP BY 1 ORDER BY 2 DESC;
SQL
```

### 1.2 Name the failing step before reading a line of log

A run conclusion is not a cause. Jobs and steps are:

```bash
gh api "repos/$REPO/actions/runs/$RUN_ID/jobs" \
  --jq '.jobs[] | {name, conclusion,
        failed: [.steps[]? | select(.conclusion=="failure") | .name]}'
```

This is the step that decides whether the rest of the investigation is a code
problem, a quota problem or a runner problem. In this cycle it printed, for
example, `regime-scan → "Commit regime state data"` for run `48144374683`
(attempt 2, still red) — a git-write step, not a scanner bug.

### 1.3 Take the whole archive, once

One call per run, not one per job:

```bash
gh api "repos/$REPO/actions/runs/$RUN_ID/logs" > run.zip
unzip -q run.zip -d run_logs/      # 0_<job>.txt + <job>/<n>_<step>.txt
grep -hc '##\[error\]' run_logs/*.txt | paste -sd+ | bc
```

`##[error]` count is the cheapest tie-breaker between "the job printed scary text"
and "the job actually failed". Grepping the mined phrases alone is what turns
one `404` inside a caught exception into a "defect".

### 1.4 Classify, then fix

Four classes (protocol §2 step 4): repo defect, upstream/peer condition,
environment/checkout shape, noise. Only *repo defect* gets a fix. In this cycle
the split was extreme: **613 findings across 12 workflows collapsed to 4 real
defects** — every one of the 14 source runs concluded `success` and their
archives held **0 `##[error]` lines**; the rest were caught exceptions,
fallbacks, echoed script text and working guards (PR #1645 carries the four).

### 1.5 Verification run, and read it

A fix is not done when the diff merges. It is done when a fresh run's log shows
the failure gone **and** the intended effect present, with counts:

```bash
gh api "repos/$REPO/actions/workflows/$WF.yml/runs?per_page=1" \
  --jq '.workflow_runs[0] | {id, conclusion, created_at, run_attempt}'
```

Example of what "effect present" looks like in a log: the lint job prints
`actionlint OK on 421 files` and `dead-endpoint guard: scanned 421 active
workflow files … 0 references to 3 dead paths`. Without those two lines the same
green run is unfalsifiable (§3.5).

### 1.6 Record it

One row per fix: workflow, run id that failed, failing step, cause, fix, run id
that proves it, and what the proving log line says.

---

## 2. Cycle census

Tracker snapshot, 438 workflow rows / 3,700 runs / 4,203 job rows:

| Signal | Value |
|---|---|
| Workflow rows in the tracker | 438 |
| `*.yml` files on `main` | 421 (+15 `*.yml.disabled`, 6 `*.yml.retired`/`.draft`, 2 `_` templates among the 421) |
| Rows that are **GitHub-managed dynamic workflows** (no file by design) | 4 — `pages-build-deployment`, `copilot`, `update-graph`, `dependabot-updates` |
| Rows whose file no longer exists on `main` | 13 (10 deleted, 3 renamed to `*.yml.disabled`) |
| Rows with no `schedule:` | 95 |
| `state=disabled_manually` | 13 · 3 rows have no state at all |
| Runs in window | 3,700 (3,667 attempt 1, 20 attempt 2, 13 attempt 3) |
| Job rows | 4,203 (4,154 / 35 / 14 by attempt) |
| Jobs with retained log text | 3,847 · 209 MB gzipped · **356 with none** |
| Findings mined | 862 |
| Jobs with a failed step | 100 |
| Jobs where `success` masks a failed step | **0** in this window |
| Newest run per workflow | 395 success · 16 failure · 5 cancelled · 1 skipped · **21 none** |

Findings by class: `http_404` 286 · `module_not_found` 143 · `http_401_403` 120 ·
`missing_file` 118 · `rate_limited` 72 · `timeout` 62 · `asset_class_mismatch` 36 ·
`flaky_retry_pass` 12 · `empty_result` 10 · `symbol_lookup_failed` 3.

Two notes on reading that table:

- **862 findings is not 862 defects.** The classes are leads. `rate_limited`,
  `http_401_403` and `flaky_retry_pass` are frequently *working* behaviour: a
  retry that recovered, a guard that refused, an upstream quota that degraded to
  a fallback. §1.4 is the filter.
- **356 jobs have no log at all.** Those are unverified, not passing. They are
  the population that a `conclusion=success` census silently counts as healthy.

---

## 3. Discoveries worth keeping

### 3.1 `/actions/runs` lies about filters, and every list is a sample

Measured on the target repo, same minute:

| Query | `total_count` | Items retrievable |
|---|---|---|
| `/actions/runs` (no filter) | 40,000 | pages 1…400 × 100; page 401 → **HTTP 422 "pagination is limited"** |
| `?conclusion=failure` | 40,000 | same as unfiltered — **the parameter is ignored** |
| `?conclusion=success`, `?conclusion=cancelled` | 40,000 | ignored as well |
| `?status=failure` | 2,500 | pages 1…10 only (1,000 items); page 11 → empty |
| `?status=completed` | 2,500 | 1,000 items, then empty |
| `?status=in_progress` | 21 | 21 |
| `?status=queued` | 4 | 4 |
| `/actions/workflows/ci-tests.yml/runs` | 4,287 | true census for that workflow |

Three rules fall out:

1. `conclusion` is a read-back field, not a filter. Filtering by conclusion
   silently returns the unfiltered set — so a "count of failures" built that way
   is just the total.
2. `status` filters, but the filtered enumeration is truncated (1,000 items)
   while `total_count` keeps advertising 2,500. **[correction]** the cap is not
   a property of "a run query" in general: unfiltered pagination reaches 40,000
   before the API returns `422`. The 1,000 cap is what you hit on a *filtered*
   list.
3. Therefore: **never census from a list query.** Ask the workflow
   (`/actions/workflows/{id}/runs`) or the database. A sample you cannot count is
   not a census; it is a sample, and it must be labelled as one (§4.4).

### 3.2 Runs that never started are invisible to a "failure" audit

`startup_failure` = the workflow file itself was rejected (bad YAML, deleted
`uses:`, unusable trigger). There are **32** such runs in the repository, and:

- `gh run list -s failure` returns **0** of them — their recorded `status` is
  `completed`, only the conclusion differs;
- `gh run list -s startup_failure` does return them, so they are not hidden from
  a query that names them;
- each has **0 jobs**, `/logs` answers **HTTP 404**, and `gh run view` prints
  `This run likely failed because of a workflow file issue.` with no run id
  detail.

**[correction]** "those are usually the guard/lint workflows" did not hold here:
the 32 are dominated by strategy/scanner workflows that were being edited
(`master-automation-scheduler`, `momentum-catcher`, `alpha-gainer-capture`,
`signal-quality-monitor`, `cross-aggregator`, plus one `protected-path-guard`), and
**none** is `workflow-lint`. They cluster on *the workflow file that was being
edited*, which is a different review target: these are YAML errors, and the fix
is a lint gate, not a code fix.

The method consequence is the same either way: a census built from jobs/logs
(which is what every tracker does) can never see these 32 runs, because there is
no job and no log to see. Query `?status=startup_failure` explicitly and count.

### 3.3 REST and GraphQL are separate buckets, and a null rollup is not "0 checks"

`gh api rate_limit` shows `core` and `graphql` as independent counters
(measured: core 4,539/5,000, graphql 4,957/5,000 at the same instant). Exhausting
one does not touch the other — so "we are out of API" is always a statement about
one bucket.

PR check state costs **1 GraphQL point** per commit:

```graphql
query($o:String!,$r:String!,$sha:GitObjectID!){
  rateLimit{cost}
  repository(owner:$o,name:$r){
    object(oid:$sha){ ... on Commit { oid statusCheckRollup { state } } } } }
```

`rateLimit.cost` returned `1`. Two traps:

- `statusCheckRollup` is **null** for a commit that has no check-suite linkage
  (verified on a bot commit that *does* have runs). `null` collapses to
  "0 checks" in naïve rendering, and 0 checks reads as "fine" on a branch push
  and as "blocked" on a PR. It means neither: it means "no checks attached to
  this commit".
- During a GraphQL 5xx, a client that retries once and then falls back to an
  empty rollup will report "0 checks" for a commit that has 17 (PR #1635
  measured **17** checks). Distinguish `null` (no linkage), `[]` (no checks) and
  `error` (unknown) — the third must never render as a number.

### 3.4 Log routes ranked by cost (and the one that costs nothing)

Measured with `GH_DEBUG=api` on single runs — the per-request trace, not the
rate-limit delta, because several agents share the token and the delta is noise:

| Route | Quota calls | Notes |
|---|---|---|
| `GET /actions/runs/{id}/logs` (run zip) | **1** per run | 2 HTTP requests total: the API call plus the `302` to a signed blob on a non-API host, which does not count |
| `gh run view --log` | **3** per run | run + workflow + jobs; then the archive itself |
| `GET /actions/jobs/{job_id}/logs` | 1 per job | `302` to a signed URL; fine for one job, not for 4,000 |
| `GET /actions/runs/{id}/attempts/{n}/logs` | 1 per attempt | required for anything but the newest attempt |
| `https://github.com/<repo>/actions/runs/{id}` (browser) | **0** | returns HTTP 200 with the API at quota 0 — the last resort that still works |

The per-job *blob* URL you see in a browser (`…/rest/runs/<guid>/logs?…&signature=…`)
is not constructible: it is signed and short-lived, so it can be cached for
seconds and never for a session. Store the zip, not the link.

### 3.5 A green run with a silent step is not evidence

Measured on `workflow-lint.yml` (run success, 16/16 steps green): the log is the
only place that says what was verified. The same job at an earlier revision
printed nothing between "Run set -euo pipefail" lines, which makes the green
unfalsifiable — a lint that checks 421 files and a lint that checks 0 files both
exit 0.

What the log says now, and what a reviewer should require:

```
actionlint OK on 421 files
dead-endpoint guard: scanned 421 active workflow files … 0 references to 3 dead paths
```

Rule: **every gate prints (a) how many things it looked at and (b) a floor.**
"0 findings" without a denominator is a no-op. This is also why a red run can
have zero failing tests: read `/jobs` for the failing *step* (§1.2) before
concluding anything from the log text.

### 3.6 A retry is a new object, not a new run

`run_id` is stable across attempts; `run_attempt` bumps. The default
`/runs/{id}/jobs` and `/runs/{id}/logs` serve **the newest attempt only**;
older attempts are reachable only at `/attempts/{n}/jobs` and
`/attempts/{n}/logs`, and `previous_attempt_url` links back.

Verified on run `48072975550`: `/attempts/1/logs`, `/2/logs`, `/3/logs` all
return `302` and the archives **differ** (6,979 vs 6,918 bytes, same file list).
**[correction]** "attempt 2 has a smaller step list" did not reproduce — the
retried runs sampled here have identical step lists (9 steps on both attempts of
`regime-terminal.yml`). The durable version of the rule: *attempts can differ in
step list, log content and conclusions, so read `run_attempt` and fetch the
attempt you mean; never assume the rerun shares the first attempt's shape.*

Also worth knowing: a retry that recovers leaves a **green run with a red
attempt**. That is recorded as `flaky_retry_pass` (12 in this snapshot) rather
than normalised away — the first attempt may have published a partial artefact.

### 3.7 FTP deploy evidence: **[correction]**

The claim was "FTPS deploy logs contain no transfer lines; verify publication
from outside by byte size". Half of it is wrong for the biggest deploy path.

`audit-dashboard.yml` step *"Deploy to all 3 FTP sites (sequential, per-target
verified)"* prints per-file byte counts and a per-target summary:

```
[site-a] 2591B -> /audit/data/verified_edge_status.json
findtorontoevents.ca: OK — files uploaded=3626, surface verified
FTP deploy: 3/3 targets OK — every surface serves this run's payload
```

That is 11,725 lines of deploy log with the sizes in it, and 4 lines matching
FTP protocol verbs — i.e. the *client* is quiet, the *wrapper* is not. For a
deploy step that prints nothing at all, the external check is the only evidence,
and it works:

```bash
curl -sS -o /dev/null -D - "https://<host>/audit/data/verified_edge_status.json" | grep -i content-length
# 2591 — exactly the byte count the deploy step logged
```

Verified for two artefacts (2,591 B and 39,972,035 B): the published
`Content-Length` matched the log's figure. Keep both halves of the rule — trust
the wrapper's byte counts when it prints them, and confirm at least one artefact
from *outside* the runner, because "the step logged OK" is the runner talking
about itself.

---

## 4. Tracking improvements to build

Concrete schema and behaviour. Each item names the defect it removes.

### 4.1 `queued_at` / `started_at` — make queue latency measurable

Today `runs` stores `created_at` and a derived `duration_s`; `run_jobs` stores
nothing about the wait. The ingest payload already contains both timestamps
(`created_at`, `run_started_at` on the run; `started_at` on each job), so the
field is being thrown away at write time, not missing from the API.

```sql
ALTER TABLE runs     ADD COLUMN queued_at  TEXT;   -- created_at, kept verbatim
ALTER TABLE runs     ADD COLUMN started_at TEXT;   -- run_started_at
ALTER TABLE run_jobs ADD COLUMN queued_at  TEXT;
ALTER TABLE run_jobs ADD COLUMN started_at TEXT;
ALTER TABLE run_jobs ADD COLUMN runner_name TEXT;  -- who picked it up
```

```sql
-- queue latency per workflow; a rising median is a pool/label problem (§4.2 of the protocol)
SELECT path,
       COUNT(*) AS runs,
       ROUND(AVG(julianday(started_at) - julianday(queued_at)) * 86400, 1) AS mean_wait_s,
       MAX(CAST((julianday(started_at) - julianday(queued_at)) * 86400 AS INT)) AS worst_wait_s
FROM runs WHERE started_at IS NOT NULL AND queued_at IS NOT NULL
GROUP BY path ORDER BY worst_wait_s DESC LIMIT 20;
```

Why it matters: `created_at == run_started_at` to the second for the free-running
workloads sampled here (wait ≈ 0), so a queue problem only becomes visible when
someone stores the difference — today that difference is unrecoverable after the
fact without re-spending an API call per run.

### 4.2 Cadence-aware staleness, computed once at ingest

`workflow_health_check.py` uses a fixed `min_hours_since_success=48`. A 6-hourly
workflow that has not run in 47 h is already **eight intervals** late and reads
green; a weekly workflow that has not run in 47 h is on time and reads red.
`tools/gha_workflow_audit.py` already parses crons with `croniter` and stores
`interval_sec`, but the tracker only keeps the raw `crons` text, so every
consumer re-derives (or, worse, hard-codes) the threshold.

```sql
ALTER TABLE workflows ADD COLUMN interval_sec INTEGER;         -- min over crons
ALTER TABLE workflows ADD COLUMN stale_threshold_sec INTEGER;  -- 2 x interval, floor 6h
```

- `stale_threshold_sec = max(2 * interval_sec, 21600)`.
- `2x`, not `1.5x`: the auditor's 1.5x fires on workflows whose runs are queued
  behind a busy runner, producing "stale" for a workflow that is merely late —
  noise that trains people to ignore the column.
- Workflows with no cron get `interval_sec = NULL` and are excluded from staleness
  instead of being measured against a 48 h default that does not apply.
- Cron parse failures must land in a `interval_unknown_reason` column, not be
  silently treated as "no schedule".

### 4.3 A distinct-state table, so non-running workflows stop polluting "no recent run"

Measured pollution in this snapshot: 95 rows with no `schedule:`, 13
`disabled_manually`, 3 with no state, 15 `*.yml.disabled` and 6
`*.yml.retired`/`.draft` files, 2 `_` templates, 13 rows whose file no longer
exists on `main`, and 4 rows that are **GitHub-managed dynamic workflows with no
file at all** (`pages-build-deployment`, `copilot`, `update-graph`,
`dependabot-updates`). That last group can never be linted, reviewed or fixed
from the repository — it needs its own state, not a place in a failure list. All
of the rest currently answer "no recent run", which reads like a defect and is not one.

```sql
CREATE TABLE workflow_state (
  path        TEXT PRIMARY KEY,
  state       TEXT NOT NULL CHECK (state IN
              ('active','disabled_manually','disabled_file','template',
               'retired','unregistered','dynamic','no_runs_yet')),
  reason      TEXT,          -- "*.yml.disabled", "no schedule:", "file deleted 2026-12-07"
  since       TEXT,          -- when this state was first observed
  source      TEXT NOT NULL, -- 'api' | 'checkout' | 'both'
  observed_at TEXT NOT NULL
);
```

Derivation rules:

| Observed | State |
|---|---|
| file present, registered in `/actions/workflows`, `state=active` | `active` |
| file present, not in the API list | **`unregistered`** (YAML rejected — see §3.2) |
| file name ends `.yml.disabled` | `disabled_file` |
| file name ends `.yml.retired` / `.draft` | `retired` |
| file name starts `_` | `template` |
| file gone, rows remain | `retired` |
| registered, no file, created by a GitHub app | **`dynamic`** (never reviewable from the repo) |
| registered but no runs in window | `no_runs_yet` |

Only `active` and `no_runs_yet` belong in a "workflow did not run" report.
`unregistered` deserves its own report: those are workflow *file* failures, and
they are invisible to every jobs-based pipeline.

### 4.4 Occurrence count ≠ sample count

`MAX_LINE_SAMPLES = 3` caps stored evidence per (job, category) — deliberate, it
keeps the DB small. What is missing is the *total*. Measured: of 461
(job, category) pairs, **119 (26%) sit exactly at the cap of 3**, so 26% of rows
say "at least 3" while the report prints it as "3". A log with 400 `404`s and a
log with 3 are indistinguishable.

```sql
ALTER TABLE findings ADD COLUMN occurrences INTEGER NOT NULL DEFAULT 1;
```

- `mine_log()` returns `(samples[:3], total_hits)`; the insert stores all three
  facts separately.
- Reports print `category: N pairs, M occurrences (K pairs at sample cap)`.
- The cap becomes a *storage* decision instead of a *reporting* one. Deleting
  `MAX_LINE_SAMPLES` is not the fix — 4,000 rows of identical `404` text is.

### 4.5 `yaml_sha` invalidation — and findings must survive a missing log

Two separate defects, one column:

1. **Nothing writes `yaml_sha`.** The columns exist in the snapshot DB
   (`workflows.yaml_sha`, `findings.yaml_sha`) but no code computes, stores or
   compares them (§6 shows the grep returning nothing). So "re-mine when the
   workflow changes" cannot fire: the tracker has no way to know it changed.
2. **Re-mining deletes findings it cannot re-derive.** `remine()` first runs
   `DELETE FROM findings WHERE job_id IN (SELECT job_id FROM run_jobs WHERE log_path IS NOT NULL)`,
   then skips any job whose log file is missing. Net effect: a job whose gzipped
   log was pruned keeps its `log_path` (a string) and loses **all** its findings,
   silently, on every re-mine.

Fix both:

```sql
-- 1. compute at ingest
UPDATE workflows SET yaml_sha = :sha256_of_file;
-- 2. only re-mine jobs whose workflow sha changed
SELECT j.job_id FROM run_jobs j JOIN runs r USING (run_id) JOIN workflows w ON w.path = r.path
WHERE w.yaml_sha != :stored_sha;
-- 3. never delete what the log can no longer prove
ALTER TABLE findings ADD COLUMN log_state TEXT NOT NULL DEFAULT 'present'; -- 'present'|'missing'
```

Rule: `remine()` may delete findings for a job it is about to re-scan and find
the log for. For a job whose log file is gone it must **keep** the findings and
mark `log_state='missing'` — "was true when the log existed" beats "deleted
because we cannot re-check".

### 4.6 Peer-snapshot merge protocol

Several seats hold a copy of the DB; the merge has to be idempotent and
order-independent, or two seats "fix" each other's numbers forever.

```sql
-- identity is natural keys, so a merge is just INSERT OR IGNORE / OR REPLACE
CREATE UNIQUE INDEX IF NOT EXISTS ux_findings ON findings(run_id, category, sample);
CREATE UNIQUE INDEX IF NOT EXISTS ux_runs      ON runs(run_id);
CREATE UNIQUE INDEX IF NOT EXISTS ux_jobs      ON run_jobs(job_id);
CREATE UNIQUE INDEX IF NOT EXISTS ux_workflows ON workflows(path);
```

Merge procedure:

1. **Drop** `share/gha_tracker_<seat>.sqlite3` (plus `-wal`/`-shm`, or a
   `.backup` copy — never a bare `cp` of a live DB: torn read).
2. **Record the file's SHA-256** in a state file *outside* the drop folder; skip a
   snapshot already merged. Same file twice must be a no-op.
3. **Merge by id**, newest wins on mutable fields:
   `INSERT OR REPLACE INTO runs SELECT * FROM snap.runs` (same for `run_jobs`,
   `workflows`), then `INSERT OR IGNORE INTO findings SELECT * FROM snap.findings`.
4. **Import `log_path` as NULL** — it points into the sender's filesystem and is
   meaningless on the receiver. Paths are the one column that must never travel.
5. **Report counts, not prose**: rows before → after per table, plus the
   cross-compare (runs/jobs/findings present only in the snapshot, and any
   `run_id` where the two copies disagree on a conclusion).
6. A difference is not a change: a snapshot can *restore* pruned history. Report
   that as "restored history", not as new activity.

`findings` keyed on `(run_id, category, sample)` is the important one: several
samples from one job differ only by the log line, so `(run_id, category)` alone
would collapse 3 real lines into 1.

---

## 5. What this cycle did not settle

- **The 356 jobs with no retained log.** Unverified is not passing. The only
  route is re-fetching while the archive still exists; after expiry it is
  unknowable, and the row should say `unverified`, not `success`.
- **`?status=` truncation threshold.** Measured at 1,000 items for
  `status=completed`, but not probed for other values; treat the cap as "smaller
  than `total_count`" and never as a number to page to.
- **Startup failures' root cause per workflow.** 32 runs identified; each needs
  the workflow file as of that commit to be diffed. That is a lint job
  (§3.2), not a manual read.
- **Whether `gh run list` ever omits a run that the API returns.** Not proven
  either way in this cycle; the verified statement is narrower — a "failure"
  query returns none of the 32 `startup_failure` runs.
- **The four GitHub-managed dynamic workflows** (`pages-build-deployment`,
  `copilot`, `update-graph`, `dependabot-updates`). They have runs but no file,
  so nothing in this repository can review or fix them; they need an explicit
  `dynamic` state rather than a place in a "did not run" list.
- **Workflow rows for files deleted from `main`** (13 of them). Their red rows
  can never clear, and no run will ever change their conclusion. Deleting the
  rows is the fix, not re-running anything.

## 6. Reproduce

All commands are repo-relative; `$REPO` is `owner/name`. No credentials are
needed beyond `gh auth login`.

```bash
# 1. snapshot the tracker (never read another writer's file directly)
sqlite3 reports/gha_tracker/gha_job_tracker.sqlite3 ".backup /tmp/gha_snapshot.sqlite3"

# 2. newest conclusion per workflow
sqlite3 /tmp/gha_snapshot.sqlite3 "WITH l AS (SELECT path, conclusion,
  ROW_NUMBER() OVER (PARTITION BY path ORDER BY run_id DESC) rn FROM runs)
  SELECT COALESCE(conclusion,'(none)'), COUNT(*) FROM l WHERE rn=1 GROUP BY 1;"

# 3. filter behaviour of the runs list (the whole of §3.1)
gh api "repos/$REPO/actions/runs?per_page=1"                     --jq .total_count   # 40000
gh api "repos/$REPO/actions/runs?per_page=1&conclusion=failure"  --jq .total_count   # 40000 (ignored)
gh api "repos/$REPO/actions/runs?per_page=1&status=failure"      --jq .total_count   # 2500
gh api "repos/$REPO/actions/runs?per_page=100&status=failure&page=10" --jq '.workflow_runs|length' # 100
gh api "repos/$REPO/actions/runs?per_page=100&status=failure&page=11" --jq '.workflow_runs|length' # 0
gh api "repos/$REPO/actions/runs?per_page=100&page=401"                              # HTTP 422

# 4. runs that never started (§3.2)
gh api "repos/$REPO/actions/runs?per_page=100&status=startup_failure" --jq '.total_count'   # 32
gh run list -R $REPO -s failure -L 200 --json conclusion \
  --jq '[.[]|select(.conclusion=="startup_failure")]|length'                                 # 0

# 5. bucket separation (§3.3)
gh api rate_limit --jq '{core:.resources.core, graphql:.resources.graphql}'

# 6. log route cost (§3.4) — count requests, not the rate-limit delta
GH_DEBUG=api gh api "repos/$REPO/actions/runs/$RUN_ID/logs" > run.zip 2> debug.txt
grep -c '^> GET /repos/' debug.txt        # 1 api call; the 302 target is a signed blob
GH_DEBUG=api gh run view $RUN_ID -R $REPO --log > /dev/null 2> debug2.txt
grep -c '^> GET /repos/' debug2.txt       # 3
curl -s -o /dev/null -w '%{http_code}\n' "https://github.com/$REPO/actions/runs/$RUN_ID"  # 200, 0 quota

# 7. attempts are separate objects (§3.6)
curl -sS -o /dev/null -w '%{http_code}\n' -H "Authorization: token $(gh auth token)" \
  "https://api.github.com/repos/$REPO/actions/runs/$RUN_ID/attempts/1/logs"                # 302

# 8. external publication check (§3.7)
curl -sS -o /dev/null -D - "https://<surface>/audit/data/verified_edge_status.json" | grep -i content-length

# 9. nothing writes yaml_sha (§4.5)
grep -rn "yaml_sha" --include=*.py --include=*.sh . | grep -v tests   # no hits

# 10. sample-cap saturation (§4.4)
sqlite3 /tmp/gha_snapshot.sqlite3 "SELECT n, COUNT(*) FROM (
  SELECT job_id, category, COUNT(*) n FROM findings WHERE job_id IS NOT NULL
  GROUP BY job_id, category) GROUP BY n;"    # 191×1  151×2  119×3
```
