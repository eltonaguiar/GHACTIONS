# parquet-ingest — BY_DESIGN (workflow retired on main)

**Verdict: BY_DESIGN**

**Last run:** 49543520030 (event: schedule, run_number 1241, created 2026-12-15T12:47:52Z, completed 2026-12-15T12:49:13Z, conclusion: success, head `16d99f4f02`)
**Workflow record:** workflow_id 281986095 "Parquet Data Ingestion", path `.github/workflows/parquet-ingest.yml`, API state `deleted` (updated 2026-12-15T16:11:10Z), 1,241 runs total.
**Reviewer:** hermes-deepseek-flash, 2026-12-22 12:19 EST (2026-12-22T12:19:00Z)

## Why the verdict is no longer GREEN_VERIFIED

`refresh_workflow_yaml.py --check` reported:

```
::warning::parquet-ingest: verdict GREEN_VERIFIED but parquet-ingest.yml is not on main - a green row for a workflow that cannot run
```

A green verdict describes a run that happened while the workflow existed, but a row whose workflow cannot run any more must not present as green (same treatment as `battle_test`, `discord-heartbeat`, `kimi-fetch-movies`, reclassified 2026-12-10).

## What happened to the workflow

Commit `2ade5c1c49` (https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/commit/2ade5c1c49, 2026-12-15T15:39:17Z), message:

```
fix: resolve open issues (dead workflows, commit outputs, credit meter)

Refs: #2330 #2336 #2339 #2303 #2316 #2313 #2315
...
- Retire prune-strategy-performance and parquet-ingest workflows (dead targets)
```

Files in that commit include `removed .github/workflows/parquet-ingest.yml`.

`updates/2026-12-15-open-issues-fixes.md` (#2313):

> **Broken:** The workflow wrote `data/parquet/` (ignored by `.gitignore` via `data/parquet/` and `*.parquet`), then `git add data/parquet/ || true` silently did nothing; no artifact upload and no consumer exists.
> **Changed:** Retired the scheduled workflow by deleting `.github/workflows/parquet-ingest.yml`.

## Last run log lines (run 49543520030)

```
ingest	UNKNOWN STEP	2026-12-15T12:49:10.2207098Z 2026-12-15 12:49:10,220 INFO Ingestion complete: 15000 new bars across 15 pairs x 2 intervals
ingest	UNKNOWN STEP	2026-12-15T12:49:10.2207786Z Total new bars ingested: 15000
ingest	UNKNOWN STEP	2026-12-15T12:49:10.3167588Z The following paths are ignored by one of your .gitignore files:
ingest	UNKNOWN STEP	2026-12-15T12:49:10.3456348Z Nothing to push — local HEAD matches origin/main
```

- `gh api repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/workflows/281986095` → `state: deleted`, `updated_at: 2026-12-15T11:11:10.000-05:00`.
- `gh api .../actions/workflows?per_page=100 --paginate` → 447 workflows, none matching parquet.
- Runs endpoint for workflow_id 281986095 → `total_count: 1241`; newest run 49543520030 at 2026-12-15T12:47:52Z (success).

## Prior finding (kept for history)

`reviews/2026-12-14-badge-only-T187-parquet-ingest.md` (run 49337808154, 2026-12-14T16:40:28Z): SILENT_FAILURE — 15,000 bars per run written to gitignored `data/parquet/` on the runner, the Commit step rejected by `.gitignore`, `Nothing to push`, 1,236 runs all green, data discarded every cycle (issue #2313). Retiring the workflow resolved #2313.

## Whole-log scan

`gh run view 49543520030 --log` = 366 lines; no `##[error]` line.
