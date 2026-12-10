# Three `GREEN_VERIFIED` rows whose workflow files no longer exist on main

**When:** 2026-12-10 ~12:50Z · **Trigger:** the freshness gate, now running against a real clone

## What the fixed gate exposed

With the gate pointed at a stale local tree it reported `no file on main 20`. Against a fresh clone of `main` it reports **39**,
and cross-checking those against the corpus verdicts found three that should not be green:

| row | file | verdict before | last known run |
|---|---|---|---|
| `discord-heartbeat` | `discord-heartbeat.yml` | GREEN_VERIFIED | 2026-12-09T00:45:14Z |
| `discord-token-selftest` | `discord-token-selftest.yml` | GREEN_VERIFIED | 2026-12-08T13:41:56Z |
| `kimi-fetch-movies` | `kimi-fetch-movies.yml` | GREEN_VERIFIED | 2026-11-26T07:40:52Z |

The live listing of `contents/.github/workflows` on `main` has **427 files** and none of those three. A green verdict describes a
run that happened while the file existed — but a row for a workflow that **cannot run any more** must not present as green. This
is the same shape as `battle_test`, whose `.yml` was retired to `.yml.retired` and which was reclassified earlier today.

## What changed

All three → `BY_DESIGN`, with the last known run id and date kept in the note as history rather than deleted. The other **36**
no-file rows were already `BY_DESIGN` — they are `.disabled`, `.draft` and retired residue, which is what that verdict means.

## The tool now names them

`refresh_workflow_yaml.py` counted "no file on main" but never asked *whose* verdict claimed otherwise. It now prints:

```
::warning::<slug>: verdict GREEN_VERIFIED but <file> is not on main - a green row for a workflow that cannot run
```

for any missing-file row whose verdict starts with `GREEN` or `PROVISIONAL`. After the three reclassifications the warning is
silent, which is the check working in both directions.

## Numbers after this cycle

| | |
|---|---|
| rows | 460 |
| GREEN_VERIFIED | **403** |
| BY_DESIGN | **53** |
| SILENT_FAILURE | 2 |
| RED | 1 |
| COST_DEFECT | 1 |
| stored workflow.yml | 421 current / 0 stale / 39 no file on main |

The two remaining green-but-odd cases are worth stating: 36 of the 39 no-file rows are deliberate residue, and every remaining
green row now has a file on `main` that a runner could actually execute.
