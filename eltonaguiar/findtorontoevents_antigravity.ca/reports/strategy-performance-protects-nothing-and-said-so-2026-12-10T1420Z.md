# `strategy-performance-no-regression` protects nothing — and the file already said so

**Checked 2026-12-10T14:20Z.** Reclassifies the row RED → BY_DESIGN and narrows what PR #2040 actually bought.

## The file's own 2026-12-09 note

`strategy-performance-no-regression.yml` opens with:

> **2026-12-09 CORRECTION - THIS WORKFLOW CANNOT FIRE, EVER.**
> `alpha_engine/data/strategy_performance.json` is listed in `.gitignore` (line 678), so it is never in a git diff: a
> `pull_request` `paths:` filter naming it can only match if someone force-adds the file. Measured: the workflow's last
> completed run was **196 days ago**, and it has no runs in the corpus window at all — not because the guard passes, but
> because it is never triggered. **The protection it describes does not exist.**

Its live trigger on `main` confirms it: `pull_request: paths: [alpha_engine/data/strategy_performance.json]` — no `push`, no
`schedule`.

## What my diagnosis got right, and what it missed

Right: the file the gate opens does not exist (raw 404; absent from the 56,873-blob tree), so `open()` raises and the script
exits 1. That is a real crash path.

Missed: **it is the smaller half of the problem.** The workflow effectively never runs, so "it fails every run for seven
months" was the wrong shape — the runs it does have are practically none, and the ones in the burst were zero-job. I wrote a
diagnosis for a workflow that was already annotated with a better one.

## What PR #2040 actually is

Merged (`b540c3cf`), with the `except FileNotFoundError` handler and the `::notice::` verified present on `main`.

It is a **defensive fix, not a restoration**: if that workflow is ever triggered, it now names the missing path and exits 0
instead of crashing. **It does not restore the guard**, and I should not have framed it as fixing the gate.

The real fix is the owner decision the file itself names:

1. un-ignore `alpha_engine/data/strategy_performance.json`, which makes the PR gate real; or
2. move the `max(prev, floor)` comparison into the writer that owns the file
   (`alpha_engine/forward_validator.py` → `save_strategy_performance()`).

Until one of those happens, this row protects nothing — which is what **BY_DESIGN** records, rather than RED, which implied a
live defect.

## Pattern

Read the file before diagnosing it. This is the second row this session where the workflow's own comments contained the
finding I then spent a cycle re-deriving (`backup-verify.yml` carries the same kind of note about its schedule). The corpus
should treat an in-file `CORRECTION`/`NOTE` header as prior art and quote it, not rediscover it.
