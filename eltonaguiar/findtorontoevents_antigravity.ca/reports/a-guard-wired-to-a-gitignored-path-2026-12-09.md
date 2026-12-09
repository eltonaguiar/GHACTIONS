# A guard wired to a gitignored path — and the non-scheduled tail — 2026-12-09 (wakeup 131)

## 1. The non-scheduled population, by staleness of last completed run

96 non-schedule rows; 67 active. Classified from `data/workflows.json` (`last_completed_run.at`):

| last completed run | count | reading |
|---|---|---|
| never ran | 4 | all `workflow_call` helpers → BY_DESIGN, correct |
| ≤ 1 day | **35** | regularly called |
| 1–7 days | 4 | occasional |
| 7–30 days | **27** | manual tools nobody has used in a week to a month |
| > 30 days | **1** | see below |

So the answer to *"were they run recently only because we specifically ran it for a fix, or does it
regularly get called"*: 35 of 67 are genuinely live, and **28 have not run in over a week**. Keeping a
`workflow_dispatch` tool enabled costs nothing at rest — the harm is not runtime, it is that a stale
manual tool looks available while its hand-maintained inputs have rotted. The one to look at first is
not stale, though: it is dead.

## 2. `strategy-performance-no-regression.yml` cannot fire, and has not, for 196 days

The workflow guards `alpha_engine/data/strategy_performance.json` — refusing a PR that shrinks the
strategy count below `max(previous, 5)`. Its trigger is:

```yaml
on:
  pull_request:
    paths:
      - 'alpha_engine/data/strategy_performance.json'
```

That file is **gitignored**:

```
$ git check-ignore -v alpha_engine/data/strategy_performance.json
.gitignore:678:alpha_engine/data/strategy_performance.json	alpha_engine/data/strategy_performance.json
```

An ignored file never appears in a git diff, so a `paths:` filter naming it can only match if someone
force-adds it. **Measured: last completed run 196 days ago, and no runs in the corpus window at all** —
not because the check passes, but because it is never triggered. The protection it advertises does not
exist.

## Landed `3cad878ac` — header correction, behaviour untouched
The header now states the gitignore line, the 196-day measurement, and the two real fixes. No trigger
changed, because changing the trigger cannot help: **a CI job cannot read an ignored file either.**

The two legitimate fixes, both owner decisions:
1. **un-ignore the path** — then this PR guard becomes real and the file gains a history;
2. **move the comparison into the writer** — `alpha_engine/forward_validator.py::save_strategy_performance()`
   refuses a write below `max(previous, 5)`, with an explicit exemption for the 30-day prune
   (`tools/prune_strategy_performance.py`), which legitimately shrinks the file.

I took neither. Un-ignoring a data file changes a repo-wide convention, and adding a raise inside a live
writer can break the pipeline; both need an owner. Deleting the workflow was the third option and I
rejected it — it would erase the record that a coverage guard was intended here.

## The general shape
`paths:` filters are the easiest way to write a gate that never runs. This one survived 196 days because
nothing checks that a `paths:` entry can actually occur — the corpus counts a workflow with no runs as
`NEVER_RAN`/one-off rather than asking *why*. The same shape would catch a typo'd path, a path in a
different case, or a path that only exists on a branch.

**Rule: a `paths:` filter is a claim that the path can change. Verify the file is tracked and
reachable by the trigger, or the gate is decoration.**

## Validation status
`gainer-predictor`'s 12:03 tick still had no run at 12:19 (16 min — inside the measured median delay of
14.9, max 56). `e2e59c6995` still waits for an `audit-dashboard` run starting after 11:17.
