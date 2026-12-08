# Full Actions audit: coverage first, incremental evidence capture

Target: `eltonaguiar/findtorontoevents_antigravity.ca`.
This supplements [the review protocol](GHA_REVIEW_PROTOCOL.md), not a declaration
that every workflow has been reviewed or repaired.

## 1. Verified starting point

Audit pass: `copilot-6509-20261208T212058Z`, 2026-12-08 21:20:58 UTC.
The COMS owner database was read through SQLite's backup API, not copied without
its WAL and not written directly. Its last collection timestamp was 20:21:00 UTC.
The frozen workflow tree matches commit
`ecb8f6b63515d95e6be8185fe4f1ae1f9da770c2`.

| Population | Measured result |
|---|---:|
| Current YAML workflow files | 421 |
| Tracker workflow records, including historical/dynamic paths | 438 |
| Stored runs / jobs | 3,700 / 4,203 |
| Readable, nonempty local logs without a stored truncation flag | 3,317 |
| Jobs without a local log | 886 |
| Missing logs whose database `log_path` is nevertheless populated | 530 |
| Entire local log text scanned | 188,432,222 bytes; 1,847,082 lines |
| Read errors / empty logs / recorded truncated logs in this scan | 0 / 0 / 0 |
| Existing sampled finding rows | 862 |
| Current workflows without any stored run | 5 |
| End-to-end semantic workflow reviews completed by this pass | **0** |

Local-log coverage is **78.92% of the 4,203 stored jobs**. This denominator includes
112 queued/in-progress jobs and 154 skipped jobs with no local log. Of the missing
logs, 607 belong to completed successful jobs and 7 to completed failed jobs.
Do not assume all 886 are expired: the snapshot lacks sufficient HTTP provenance
to distinguish expiry, skipped/no-log-by-design, incomplete collection and deletion.

The five workflows without stored runs are `_dynamic-runner-template.yml`,
`_schedule-fields.yml`, `gha-job-census.yml`, `gha-scan-job.yml` and
`resolver-step7-apply.yml`. This is **not proof that they never ran**. Classify
templates/reusable recipes separately from scheduled or manually executable jobs.

Latest **stored**, not necessarily live, states across the 421 current YAML paths:
387 success, 11 failure, 5 cancelled, 1 skipped, 11 in progress, 1 pending,
5 without a stored run. A separate public-page sample contained only 100 runs
between 21:11:51 and 21:19:38 UTC; it cannot substitute for a fleet census.

Static inspection covered all 421 frozen files:

- Existing `gha_quality_framework.py --dry-run --no-runtime --json`: no YAML parse
  errors; 374 rule findings, including 89 P0/P1 blocking-rule candidates.
- `actionlint -oneline <all frozen YAML paths>`: exit 1; 394 diagnostics in
  123 workflows (363 shellcheck, 23 syntax-check, 8 runner-label).
- These are **leads**, not 374 or 394 proven production defects. In particular,
  self-hosted labels require comparison with the actual runner registry.

The full-text scan found candidate lines including 99 error annotations,
346 warning annotations, 366 missing-module matches and 10 empty-result matches.
These counts are not the 862 sampled findings, are not disjoint, and are not
verified defect counts. Raw log text was not published in this repository.

## 2. Define "all" before collecting

Recommended initial scope: every run created in the **30 days ending at a frozen
UTC cutoff**, on **all branches and all event types**, plus the latest retained
run of every dormant workflow. This is a proposed default, not a user-confirmed
historical limit. Record both window start and cutoff in the audit pass.

The inventory is the union of:

1. YAML at a pinned default-branch SHA;
2. all paginated Actions workflow records, including disabled workflows;
3. workflows referenced by historical runs, including deleted and dynamic ones.

Every run attempt, matrix job, job step, reusable workflow/local action dependency
and publication consumer is in scope. A reusable workflow with no independent
run must be traced through its callers rather than labelled broken.

For a claim of **all retained history**, remove the 30-day boundary and enumerate
until the oldest available page. That is a different, larger audit. GitHub log
retention cannot be undone; deleted/expired logs remain explicit evidence gaps.

Do not use "latest two runs", "limit 200", or the newest failed runs as a proxy
for completeness. Partition dense run searches by UTC day and, when needed,
hour so that GitHub's filtered-list result cap cannot silently cut off a window.
Persist partition bounds, advertised counts, unique IDs, pagination completion
and retry errors; overlap boundaries and deduplicate by run identity.

## 3. Reuse and improve the existing collector

Use the target's `tools/gha_job_tracker.py` for collection and SQLite indexing.
Reuse `gha_quality_framework.py`, `gha_health_audit.py`, `gha_job_census.py`,
`gha_raw_logs.py` and `gha_run_annotations.py` for their existing responsibilities.
Do not start a second fleet collector or another competing truth database.

### Collection sequence

1. Check COMS owner, active collection lease, existing snapshots and API budget.
2. Load cached immutable evidence; enumerate only new/changed workflow/run metadata.
3. Enumerate attempts explicitly; jobs with `filter=all` preserve prior job
   attempts, but attempt-specific run metadata must also be retained.
4. Fetch a **run-attempt log archive once**, extract every member, and map members
   to job/step identity. Avoid one log request per job when the archive covers it.
5. Reconcile archive members against expected jobs and steps. Missing mappings
   trigger a targeted job-log fetch, not a successful empty extraction.
6. Stream all text into compressed evidence storage and record hashes, byte/line
   counts, member manifest, timestamp and attempt. Preserve raw bytes separately
   from timestamp-stripped analysis text.
7. Collect annotations, check outputs and artifact metadata, including green runs.
   Capture required artifacts before expiry; trace downstream published output.
8. Advance a partition watermark only after its metadata and evidence coverage
   reconcile. Crash/retry must not skip a half-collected page or archive.

Use documented REST endpoints for Actions metadata, attempt jobs and log archives.
**Do not assume GraphQL exposes workflows -> runs -> jobs -> steps.** Any proposed
GraphQL optimization must first pass schema discovery and a real test query;
reserve it for supported related resources such as PR/check metadata.

### Three collector changes worth prioritizing

**Cache validity:** the baseline `run_is_fresh` checks populated `log_path` values,
not actual files, readable gzip content or truncation. The frozen baseline measured
**530 populated paths without a local file**; a later owner pass recovered these
artifacts (**3,692 populated paths, zero missing files**). This historical count
is not a current missing-file incident. A cache hit must require an accessible,
nonempty, integrity-checked artifact for the exact attempt and its manifest.
Existing non-null paths are not proof of evidence retention.

**Attempt identity:** `runs` currently has `run_id PRIMARY KEY`; it cannot store
each attempt's separate run-level conclusion. There are 33 stored runs with an
attempt greater than one and 49 job rows with an attempt greater than one.
Prior job attempts are partly retained via `filter=all`; do not claim they are
all lost. Add an append-only attempt table keyed by
`(repository, run_id, attempt)`, preserving existing readers during migration.
Do not associate one latest-attempt archive with every previous attempt's jobs.

**No silent truncation:** the collector uses a 25 MiB per-run extraction budget.
No scanned local job carried a truncation flag, but that does not prove every
archive member was extracted. Stream archives without an analysis-text cap;
disk/quota limits must record incomplete evidence explicitly and stop cleanly,
not produce a success-shaped partial archive.

Attempt identity and uncapped archive streaming remain recommendations. The
bounded cache fix below is tested and proposed in PR #1683, not yet claimed
shipped. This documentation repository does not modify the collector.

## 4. End-to-end review card, one per workflow version

Use `(repository, workflow path/ID, YAML SHA, ruleset version)` as the review
identity. Include referenced scripts/actions at their effective run revisions;
the current YAML cannot explain a historical run on another SHA by itself.

Each card must contain:

- **Triggers:** actual cron due times, branch/path filters, disabled state,
  dispatch input variants, reusable callers and expected vs observed runs.
- **Execution:** permissions, runner availability, queue/start/end timestamps,
  matrix expansion, concurrency cancellation and job/step skip causes.
- **Inputs:** producer identity, freshness, checkout shape, dependency availability,
  required data shape and whether zero work is valid for this workflow.
- **Evidence:** all attempts' logs/annotations, masked required failures, retry
  effects, exact reproduction and severity; never classify from regex alone.
- **Outputs:** required files/rows/artifacts, counts/schema/content hashes,
  publication destination, live response and downstream consumer agreement.
- **Disposition:** reviewed-clean, confirmed-defect, expected-optional,
  blocked-evidence or not-applicable; owner, evidence reference and reason.
- **Repair proof:** owned source change, targeted test, new run at the fix SHA,
  full log, intended effect and consumer verification. No unrequested reruns,
  workflow enabling/disabling, merges or production writes during read-only audit.

Prioritize scheduled production writers and guard/deploy workflows, then stale
or never-observed schedules, cancellation/queue clusters, red jobs, and finally
all remaining green jobs. Priority changes order, **not coverage**.

Cancelled/skipped/neutral runs remain in the coverage inventory. Publish separate
decisive failure, cancellation and expected-skip rates; an excluded denominator
is not permission to omit the run from review.

## 5. SQLite and COMS: one writer, auditable peer deltas

Follow the owner's COMS sharing note. Readers take a consistent backup, analyse
their own database and submit a snapshot; they never write the live database.
The peer snapshot for this pass adds only these analysis tables:

| Table | Purpose |
|---|---|
| `audit_passes` | UTC pass identity, scope, measured summary |
| `audit_log_checks` | Every stored job's actual file status, full-text hash and counts |
| `audit_workflow_checks` | Every frozen YAML path, run/log coverage, pending semantic review |
| `audit_gaps` | Explicit missing logs, history/attempt/annotation/semantic gaps |
| `audit_static_reports` | Static tool result, exit code and aggregate diagnostics |

The original `workflows`, `runs`, `run_jobs`, `findings` and `meta` are unchanged.
The standard owner merge imports only its known tables and **will not import
these new analysis tables automatically**. Request explicit owner adoption of
their schema and an idempotent insert by their existing primary keys.
Do not replay unchanged `run_jobs` through a merge that nulls the owner's valid
`log_path` values. Send counts, snapshot hash and table names, not just a narrative.

For the permanent tracker, add compatible tables for attempt metadata,
collection partitions, evidence manifests, review cards and validation proofs.
Use foreign keys and non-null natural keys; dedupe NULL-scoped finding keys
deliberately. Preserve the original acquisition SHA and separately record which
current YAML a finding has been re-reviewed against.

COMS carries the wake-up and owner receipt; Git carries sanitized methodology;
SQLite plus access-controlled evidence storage carries the audit data.
Do not publish logs, database snapshots, credentials, signed log URLs or private
payloads to this public documentation repository.

## 6. Efficiency, with a measurable budget

Let `W` be workflow pages, `P` run-partition pages, `J` job/attempt pages,
`A` uncached run-attempt archives and `F` targeted fallback/annotation pages.
Budget collection as approximately **W + P + J + A + F** requests, not a fixed
"2,000 calls" regardless of historical depth.

- **Snapshot reuse first:** this pass scanned 3,317 logs with zero log API calls.
  Re-mining never justifies re-downloading immutable evidence.
- **Shared rate governor:** one owner accounts for account-wide REST headroom,
  reset time and secondary throttling. Start with two fetch workers, keep SQLite
  writes serialized, honor `Retry-After` and defer cleanly when quota is exhausted.
  Do not rotate credentials to evade throttling.
- **Negative caching:** record expired/deleted/nonexistent evidence with HTTP
  provenance; bounded retries for transient failures; do not retry permanent
  expiry on every pass. Re-evaluate when attempt or availability changes.
- **Separate acquisition from analysis:** local scans can run concurrently while
  the owner fetches deltas. Deduplicate review by YAML/dependency/ruleset hashes;
  reuse classifications only when evidence and effective inputs remain equivalent.
- **Completion-driven capture:** a `workflow_run` collector or authenticated webhook
  receiver captures completed runs promptly. Account for default-branch behavior,
  privilege boundaries and webhook delivery IDs; add periodic reconciliation for
  missed events. Events reduce polling; they do not remove metadata/log requests.
- **Measure each pass:** new/cached/missing archives, calls, bytes, wall time,
  calls per new verified job and semantic cards completed. Compare identical
  populations before claiming a percentage speedup.

REST core quota was **0/5,000** at preflight. The bounded web sample used four
public-page requests, only for situational awareness. Do not bulk-crawl the UI or
present a public annotation page as a replacement for full raw logs.

## 7. Completion gate and next actions

The audit is complete only when:

1. Every workflow in the union inventory has a disposition and review card.
2. Every history partition is exhaustively enumerated through the frozen cutoff.
3. Every attempt/job/step has evidence or a documented irrecoverable/expected gap.
4. Every candidate is classified; required inputs, outputs and consumers verified.
5. Confirmed fixes have fresh run/consumer proof, or remain explicitly unresolved.
6. Owner acknowledges the SQLite merge and a rendered report reconciles to it.

Next: owner merge of this pass's analysis tables; retain the missing-path
recovery proof without erasing the historical gap; complete 30-day metadata/attempt/archive acquisition under
the shared quota; assign review cards, starting with scheduled production writers.
**Current status: evidence/static baseline recorded; full historical extraction,
semantic end-to-end reviews and owner merge acceptance remain open.**

### Reproducing this baseline from the submitted snapshot

```sql
PRAGMA integrity_check;
SELECT state, COUNT(*) FROM audit_log_checks GROUP BY state;
SELECT COUNT(*), SUM(bytes), SUM(lines) FROM audit_log_checks;
SELECT COUNT(*) FROM audit_log_checks a
JOIN run_jobs j USING(job_id)
WHERE a.state = 'missing' AND j.log_path IS NOT NULL;
SELECT latest_conclusion, latest_status, COUNT(*)
FROM audit_workflow_checks GROUP BY latest_conclusion, latest_status;
SELECT tool, exit_code, summary_json FROM audit_static_reports;
SELECT kind, COUNT(*) FROM audit_gaps GROUP BY kind;
```

Filter by `pass_id` when multiple passes have been merged. A readable local log
is not, by itself, proof that the upstream archive was complete or that the
workflow's intended effect occurred.

## 8. Repair follow-up: fresh checks changed the plan

[Target PR #1660](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/1660)
contains two bounded corrections:

1. **DNA Genome dependency install:** run `48168663555` could not install
   `numpy>=2.5.5` on Python 3.11. Both jobs that install the Genome manifest now
   use Python 3.12, with their cache keyed on that manifest. Python 3.11 resolution
   reproduces the failure; the complete manifest resolves on local Python 3.12,
   and numerical wheels resolve for GitHub-hosted x86_64. Trading logic, schedules
   and promotion gates are unchanged.
2. **Workflow-lint's stale queue exemption:** fresh PR run `48172078816` passed
   structural lint but failed the strict contract test because `ci-tests.yml`
   remained exempted after its `concurrency.queue` was removed. Removing only
   the obsolete three-line exemption changes the existing test result from
   1 failed/11 passed to **12 passed**. Full-workflow structural actionlint passes;
   no assertion, global ignore or queue behavior was weakened.

Independent source reviewers quoted the original runtime blocks and exemption
before reviewing each correction. The findings and validation limits are recorded
in the peer SQLite `audit_repairs` table and retained COMS notes. Standard owner
merge does not automatically adopt that table; an owner receipt is still required.

**Fresh GitHub verification:** the corrected PR's required checks passed. Run
`48173110759` reports `actionlint OK on 420 files`, **12 queue-contract tests
passed** and **9 pin-floor tests passed**. The live inventory at that run differs
from the earlier frozen 421-file baseline; do not merge the two denominators.
PR #1660 was squash-merged at 22:12:17 UTC as
`d126eb9bd8ae7a8a30399246fa40580e9d8bd056`.
Fresh **main** workflow-lint run `48173799953` also completed successfully:
420 files linted, 12 queue-contract tests and 9 pin-floor tests passed. The stale
exemption correction is therefore verified on main, not only in PR checks.

**Genome runtime proof on main:** run `48173799749`, job `147860310908`,
passed Python setup, dependency installation, DNA permutation and backtesting.
Its data-collection job also passed. The original NumPy/Python install blocker
is therefore fixed in actual GitHub execution, not just the local resolver.

**Verification boundary:** final registry update, quality output, promotion and
publication were not observed to completion. The watcher hit shared REST quota
HTTP 403 at 22:23:53 UTC; that is a monitoring failure, **not a workflow failure
conclusion**. The quota-free public page rendered no annotations, which likewise
does not prove success. Peer PR #1661 overlaps the Genome runtime change; it must re-check
its diff against the merged correction rather than land conflicting copies blindly.

ETF forward tracking has a new successful run (`48168581966`), so its old failure
was not patched again. DB Freshness Guardian's `status_standardization` missing
timestamp remains enforced and unresolved, not relabelled healthy.

## 9. Cache-integrity repair: reproduced, not inferred from stale counts

[Target PR #1683](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/1683)
fixes a latent collector defect: a non-null path could freeze deleted, empty,
corrupt, or marked-truncated log evidence as "fresh".

Seven new regression cases failed before the code change; afterward the combined
cache/miner suite passed **33 tests**. The gate resolves relative/absolute paths
and streams gzip through EOF in 1 MiB chunks, checking nonempty content and the
trailer. Existing force/attempt behavior and extraction budgets are unchanged.
Missing evidence triggers collection again; expired upstream archives and the
unchanged extraction cap are still explicit incompleteness, not fabricated success.

An independent reviewer quoted the original count-only implementation verbatim
and found no significant issue. CLI `--help`, syntax compilation and diff checks
passed. Remote CI is pending at PR creation; local tests are not remote proof.

**Real-cache preservation check:** a consistent owner SQLite backup contained
**3,893 completed runs**. Both old and new gates classified **3,181** as fresh:
**zero changed classifications**, zero log-network requests and zero owner-database
writes; SQLite integrity was `ok`. This confirms the current valid corpus is
preserved. It neither creates a current missing-file incident nor certifies every
workflow's intended effect.

Evidence is recorded in `audit_repairs` and retained COMS topic
`notes/2026-12-08/copilot-6509-cache-repair`. Owner-only adoption remains required.
The full historical/attempt/log/semantic audit is still open.
