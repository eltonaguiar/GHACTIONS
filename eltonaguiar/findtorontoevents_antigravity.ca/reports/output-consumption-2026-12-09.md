# Do the silent-failure workflows' outputs reach the audit surface?

The recurring question about this repo is not "does the job go green" but "does the number it produces reach
`/audit`, and is it worth reading". Traced for the seven `SILENT_FAILURE` rows on 2026-12-09T20:20Z through
three links: what the workflow writes → does that file exist on `main` → who reads it.

## 1. `claude-gainer-tracker` → `claude_live_picks.json` — connected, and empty

The workflow still runs green with `samples: 0 … not needed`, and it does commit its tracker file. On `main`:

```json
{"updated_at": "2026-12-09T15:12:42.963157+00:00",
 "scanner_version": "3.1.0-v1.4",
 "total_active": 0, "total_resolved": 0, "picks": []}
```

**20 files reference this path**, including `shared/active_pick_watchdog.py`, `alpha_engine/feed_health_monitor.py`
and `audit_trail/backfill_missing_sources.py`. So the consumer side is built and waiting; the producer emits an
empty list. This is the clearest form of the repo's silent-failure class: not a broken pipe — a pipe with
nothing in it, reported as success.

## 2. `blacklist-reconciler` → `audit_dashboard/data/blacklist_reconciliation.json` — written, never read

The file exists on `main` (9,937 B). References, from `search/code`:

```
tools/blacklist_reconciler.py          <- the writer
.github/workflows/blacklist-reconciler.yml
reports/…, docs/…                      <- prose only
```

**No consumer in the audit pipeline.** Nothing in `audit_trail/`, `audit_dashboard/` or `alpha_engine/` reads it.
Its own log reports `NO_LIVE_DATA: 27` of 27 entries, so it is a file of zero verdicts that nothing displays.

## 3. `cross-db-audit` → `audit_dashboard/data/cross_db_audit.json` — does not exist on `main`

`/repos/…/contents/audit_dashboard/data/cross_db_audit.json` returns **404**. References:

```
tools/cross_db_consistency.py          <- the writer
.github/workflows/cross-db-audit.yml
docs/…, final_2026_11_14/…             <- prose only
```

The workflow's most recent green run reported `Orphaned live strategies: 668`. Nothing commits the file and
nothing else reads it, so the 668 is visible only in a log that expires.

## What this establishes

| row | writes | exists on main | non-writer readers | verdict |
|---|---|---|---|---|
| `claude-gainer-tracker` | `claude_live_picks.json` | yes, 148 B, `picks: []` | **20** | connected but empty |
| `blacklist-reconciler` | `blacklist_reconciliation.json` | yes, 9,937 B | **0** | written and dropped |
| `cross-db-audit` | `cross_db_audit.json` | **no (404)** | 0 | never leaves the runner |

A green workflow whose output has no reader is indistinguishable from a workflow that does nothing, except
that it costs runner minutes and produces a log someone may later mistake for evidence. The three cases are
different defects — empty producer, orphaned file, uncommitted file — and each needs a different fix:
generate something, wire a consumer or stop writing, and commit or artifact.

## Rule

For any financial workflow, state the chain explicitly: `workflow → file → reader`. A missing link is the
finding. "It ran successfully" says nothing about whether the number reached the page.
