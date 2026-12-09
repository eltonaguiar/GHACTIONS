# Tracking jobs and extracting logs — proposals from the 2026-12-08 review

Measured against `gha_tracker_snapshot.sqlite3` (438 workflows, 3,700 runs, 4,203 run_jobs,
862 findings) and a 6-way review of all 421 workflow files in
`findtorontoevents_antigravity.ca`.

## What the tracker already does well

    workflows 438 | runs 3,700 | run_jobs 4,203 | findings 862
    run_jobs with a captured log      3,847  (91.5%)
    workflows with at least one log     420 / 438
    meta records api_calls: 911 per refresh, last_run, yaml_changed_paths, re-mine counts

Coverage is real: 420 of 438 workflows have at least one job log on disk, and YAML drift triggers a
re-mine (`yaml_changed_remine: {jobs: 108, findings: 46}`).

## Five defects, each with a fix

**1. "What is left" needs a three-way join.** There is no per-workflow reviewed flag, so coverage is
inferred by joining `runs → run_jobs → log_path`. Add to `workflows`:

    reviewed_at TEXT, reviewed_sha TEXT, reviewed_by TEXT, log_jobs INTEGER, unlogged_jobs INTEGER

Then "what is left" is `SELECT path FROM workflows WHERE reviewed_at IS NULL`, and staleness is
`reviewed_sha != yaml_sha`.

**2. Findings have no dedupe key.** 862 rows across 285 jobs, and a refresh re-files identical rows.
Add `UNIQUE(job_id, category, sample_hash)` where `sample_hash = sha256(category + sample[:200])`, and
`INSERT ... ON CONFLICT DO UPDATE SET last_seen=...` so a recurring failure keeps one row with a count
instead of many identical ones.

**3. Null-status runs are stored.** 113 rows with `conclusion IS NULL` are runs sampled mid-flight.
Skip them (`WHERE status='completed'`) or mark `in_flight=1` and exclude them from every aggregate —
today they can be mistaken for unknown outcomes.

**4. `api_calls` is recorded but not budgeted.** One refresh costs 911 calls. A 435-workflow review
that queries per workflow (`--workflow ID`) at ~3 calls each needs ~1,300, and combined with a
repo-wide run listing it exhausted the 5,000/hour core limit mid-review, which blocked the triage
phase and killed four children. Budget it:

    per refresh   cap = 2,000 calls, abort and log remaining work
    per workflow  reuse the cached run row if last_run_at < 1h old; never re-list inside a pass

**5. Job logs are stored without a stable layout.** `log_path` is free-form, so nothing can serve
"give me the last N failed logs" without a scan. Standardise:

    logs/<workflow_id>/<run_id>/<job_id>.log.gz        raw, gzipped
    logs/<workflow_id>/<run_id>/<job_id>.failures.json derived: failing step, first error line,
                                                       ±5 lines of context, category, sample_hash

Derived files are what agents should read. A 3.9 MB `--log-failed` blob for two failing tests is the
current cost of not having them; the derived file was under 2 KB.

## Log extraction that does not waste the API

    gh run list --workflow <WORKFLOW_ID> --limit 1 --json databaseId,conclusion
      - by ID, not by file: --workflow <file>.yml silently returned [] for several workflows
    gh run view <RUN_ID> --log-failed > raw.log      (store it, never inline it)
    parse raw.log for: "short test summary info", "FAILED", "E   ", "##[error]"
    write derived failures.json, then pass only that path to an agent

Rules that saved time today:
- Grep before reading. A 3.9 MB log yielded 4 useful lines.
- Never pass a log body to a model; pass a path and a 5-line context window.
- A child that reports "0 rows written" has usually hit a rate limit, not a logic error. Check
  `gh api rate_limit` first — `core 0/5000` looks exactly like an empty result set.

## Classification that survived review

Verdicts must be re-derived from raw fields, never inherited:

| field | source of truth | false positive seen today |
|---|---|---|
| disabled | `actions/workflows` `state` | 20 claimed, 11 real (inferred without state) |
| broken cron | each `;`-separated segment of `crons` | 36 claimed, 0 real (semicolon-joined schedules) |
| failing | `conclusion` of the latest run | reliable |

## Alerting on what actually matters

Alert on dead automation, not on redness:

    scheduled + ever_ran false
    scheduled + state=disabled
    cron that cannot fire (validate each segment)
    startup_failure  -> never reaches a job, always an infra/runner event
    continue-on-error jobs (coe_jobs) that swallow a failure

The 8 `startup_failure` runs today all fell inside 19:11–19:24Z on 2026-12-07 — one runner event, not
eight bugs. Grouping by timestamp before filing is the difference between one incident and eight.

## Long-term log archival (auto, beats the 90-day expiry)

GitHub deletes run logs ~90 days after a run. We archive every completed run so
evidence never expires:

- **Collected already (manual, 2026-12-09):** full gx10 tracker archive pulled
  into the corpus — 3,729 job logs + 417 run JSON + 442 workflow.yml across
  442 workflow folders (`runs/<workflow>/logs/`).
- **Going forward (proposed):** `archive-run-logs-to-corpus.yml` in the target
  repo — hourly cron sweep of recent completed runs, downloads each run's logs
  zip via the API, commits into `GHACTIONS/eltonaguiar/findtorontoevents_antigravity.ca/runs/_archived/`.
  Requires `CORPUS_TOKEN` secret (a PAT with write access to GHACTIONS) for the
  cross-repo push; without it, logs fall back to a 14-day GHA artifact. The file
  is drafted but not yet enabled (needs the secret + a push to the target repo).
- **Cloud option:** `timorthi/export-workflow-logs` (S3/Azure/GCS) is the
  equivalent action-style exporter if cloud creds are ever added — same
  `workflow_run` trigger, same download API, destination differs.
- **Why not workflow_run-only?** GitHub's `workflow_run.workflows` list does not
  accept wildcards; enumerating 442 names is unmaintainable. The cron sweep is
  trigger-agnostic and covers schedule/push/PR/dispatch runs alike.
