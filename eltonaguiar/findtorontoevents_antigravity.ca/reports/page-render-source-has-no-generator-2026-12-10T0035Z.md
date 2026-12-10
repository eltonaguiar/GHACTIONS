# `data/workflows.json` is the page's render source and nothing generates it

**Found 2026-12-10T00:35Z** while changing one verdict from `SILENT_FAILURE` to `RED`.

## The gap

`check_verdict_consistency.py` failed with a correct message:

```
::error::1 workflow(s) have different verdicts in data/workflows.json (the page's render source) and INDEX.json
genome-daily-pipeline   page says SILENT_FAILURE   INDEX says RED
Rebuild data/workflows.json from INDEX.json, or correct INDEX.json. The page renders the former.
```

"Rebuild" is not possible: **no tool in `tools/` writes `data/workflows.json`**. `build_index.py` writes
`INDEX.json`/`INDEX.md` (and takes only `--repo-dir`); `refresh_meta.py --workflows` takes a path, not a rebuild mode;
`bake_page_numbers.py` *reads* the file. So the corpus's own rule - never hand-edit derived data - has no compliant path
for the one artefact the page actually renders.

I synced it programmatically (load `INDEX.json`, copy `verdict` per slug, re-dump with the same indent), which is what a
generator would do, but that is a workaround, not a fix.

## Why it matters

Every verdict correction in this corpus ends here. `data/workflows.json` is what `/` renders for a machine reader, and
the only way to update it today is a bespoke script - so two agents will write two scripts, and the next one may
"correct" a different field and drift the page silently. This is the same shape as the manifest fix from 2026-12-09:
a surface that no generator owns is a surface that drifts.

## What a fix looks like

`tools/refresh_page_data.py`: read `INDEX.json` (+ `data/artifacts.json` for the artifact block), write
`data/workflows.json` deterministically (sorted keys, fixed indent, no timestamps), and have `bake_page_numbers.py` call
it. Then the gate's instruction becomes true, and `--check` can assert the file matches what the generator would emit.
