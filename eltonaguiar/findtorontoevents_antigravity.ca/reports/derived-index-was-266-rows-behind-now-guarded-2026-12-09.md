# The derived index was 266 rows behind its own sources — and that class is now caught — 2026-12-09 (wakeup 44)

## The measurement
The corpus rule is *"the index is derived. Rebuild it; never hand-edit it."* Nothing checked it. Comparing
`INDEX.json` against the `WORKFLOWS/<slug>/meta.json` files it is built from:

| | |
|---|---|
| rows compared | **442 / 442** |
| rows whose `last_completed_run.id` disagrees | **266** |
| rows disagreeing on `verdict` / `workflow_state` / `priority_quadrant` / `event_type` / `category` | **0** |
| newest `last_completed_run` in `INDEX.json` | `2026-12-09T00:16:00Z` |
| newest in the meta files | `2026-12-09T04:48:15Z` |

So the index was ~4.5 h stale on the one field that moves constantly, and correct on every semantic field.

**The page was not affected.** `data/workflows.json` — the file `index.html` actually fetches — already
matched the meta files **442/442**. `INDEX.json` was the laggard, not the display. Worth stating because the
instinct is to assume a stale index means a stale page.

## Rebuilt with the canonical tool
`tools/build_index.py --repo <root>` (pure local: `argparse`, `json`, `Counter`, `pathlib`; no network).
Result: 442 workflows, and the verdict distribution **unchanged** —

```
BY_DESIGN 18 · NEVER_RAN 4 · GREEN_VERIFIED 354 · COST_DEFECT 3
PROVISIONAL_GREEN 44 · SILENT_FAILURE 14 · RED 5
```

That the verdicts did not move is the check that the drift really was `last_run`-only: a rebuild that
changed verdicts would have meant the index had been hand-edited, or that verdicts changed without a rebuild.

## The guard, with the severity split that makes it usable
`validate_corpus.py` now compares the derived index against its sources, and treats two kinds of
disagreement differently:

| disagreement | severity | why |
|---|---|---|
| `verdict`, `workflow_state`, `priority_quadrant`, `event_type`, `category` | **fatal** — exit 1, names both values | the index was hand-edited, or a verdict changed without a rebuild. Neither is ever legitimate. |
| `last_completed_run` newer in meta.json | **INFO** — count + largest lag | ordinary: collection refreshes meta.json continuously, the index is rebuilt in batches. Failing here would fail every few minutes. |

Controls (`tests` in the same style as the earlier marker guard):

| control | expected | actual |
|---|---|---|
| index says `GREEN_VERIFIED`, meta says `RED` | fail | **exit 1**, `DRIFT x.verdict: meta='RED' index='GREEN_VERIFIED'` + the rebuild command |
| index 240 min behind on `last_run`, verdicts agree | pass | **exit 0**, `INFO: 1 rows … (max lag 240 min)` |
| in sync | pass | **exit 0**, `OK: corpus is internally consistent` |

CI on the commit that added it: **`48243156117` → completed / success** (`60e5f39a`, HEAD == origin/main).

## Why this one matters more than the average guard
Every number on the landing page — counts, quadrants, the work order an agent follows — is derived from
`INDEX.json`. A derived artefact that silently lags its source is the same shape as the other three failures
this session: the panel-freshness test matching a renamed step, the registry entry standing in for a reader,
and `regen_ok = true` before the guard branch. **All four read an absent or stale signal as a good one.**
