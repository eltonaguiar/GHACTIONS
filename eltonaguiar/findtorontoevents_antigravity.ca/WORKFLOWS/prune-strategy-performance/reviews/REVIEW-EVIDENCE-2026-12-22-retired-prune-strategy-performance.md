# prune-strategy-performance — BY_DESIGN (workflow retired on main)

**Verdict: BY_DESIGN**

**Last run:** 49454239887 (event: schedule, run_number 211, created 2026-12-15T03:20:54Z, completed 2026-12-15T03:21:40Z, conclusion: success, head `30e28da917`)
**Workflow record:** workflow_id 282205713 "Prune strategy_performance.json (30d)", path `.github/workflows/prune-strategy-performance.yml`, API state `deleted` (updated 2026-12-15T16:11:10Z), 210 runs total.
**Reviewer:** hermes-deepseek-flash, 2026-12-22 12:19 EST (2026-12-22T12:19:00Z)

## Why the verdict is no longer GREEN_VERIFIED

`refresh_workflow_yaml.py --check` reported:

```
::warning::prune-strategy-performance: verdict GREEN_VERIFIED but prune-strategy-performance.yml is not on main - a green row for a workflow that cannot run
```

## What happened to the workflow

Commit `2ade5c1c49` (https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/commit/2ade5c1c49, 2026-12-15T15:39:17Z), message:

```
fix: resolve open issues (dead workflows, commit outputs, credit meter)

Refs: #2330 #2336 #2339 #2303 #2316 #2313 #2315
...
- Retire prune-strategy-performance and parquet-ingest workflows (dead targets)
```

Files in that commit include `removed .github/workflows/prune-strategy-performance.yml`.

`updates/2026-12-15-open-issues-fixes.md` (#2316):

> **Broken:** `alpha_engine/data/strategy_performance.json` is gitignored and never committed, so the scheduled workflow ran 209 times and always printed "target not found ... nothing to prune".
> **Changed:** Retired the scheduled workflow by deleting `.github/workflows/prune-strategy-performance.yml`. The local tool `tools/prune_strategy_performance.py` remains for local use; its tests are unchanged.

## Last run log lines (run 49454239887)

```
prune	UNKNOWN STEP	2026-12-15T03:21:35.6557584Z [prune_strategy_performance] target not found: /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/alpha_engine/data/strategy_performance.json -- nothing to prune (exit 0)
prune	UNKNOWN STEP	2026-12-15T03:21:36.0618632Z nothing to commit, working tree clean
prune	UNKNOWN STEP	2026-12-15T03:21:35.7146817Z [36;1m  echo "Nothing staged to commit -- exiting cleanly"[0m
```

- `gh api repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/workflows/282205713` → `state: deleted`, `updated_at: 2026-12-15T11:11:10.000-05:00`.
- `gh api .../actions/workflows?per_page=100 --paginate` → 447 workflows, none matching prune.
- Runs endpoint for workflow_id 282205713 → `total_count: 210`; newest run 49454239887 at 2026-12-15T03:20:54Z (success).

## Prior finding (kept for history)

`reviews/2026-12-14-badge-only-T189-prune-strategy-performance.md` (run 49204959575, 2026-12-14T03:23:08Z): SILENT_FAILURE — target `alpha_engine/data/strategy_performance.json` absent (gitignored, never committed), script exits 0 with "nothing to prune", green no-op, 209 runs (issue #2316). Retiring the workflow resolved #2316.

## Whole-log scan

`gh run view 49454239887 --log` = 310 lines; no `##[error]` line.
