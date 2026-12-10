# A blocking financial gate that never started

**Measured 2026-12-10T00:50Z.**

## The incident

`money-ready-registry-gate` is a **blocking** gate: it fails when `money_ready_verdict.py` declares a class MONEY_READY
while the canonical `pf_registry` rates it below the Tier-2 PF floor. Its header records the 2026-05-19 decision to flip
it from warn-mode to blocking, with `continue-on-error` removed.

On 2026-12-09 it ran twice and **failed both times with zero jobs**:

| run | started | sha | conclusion |
|---|---|---|---|
| `48265967321` | 08:58:17Z | `ce4e7c97` | failure, **zero jobs** |
| `48284872209` | 10:48:14Z | `73ce5df9` | failure, **zero jobs** |

`gh run view --log-failed` returned **0 lines** for both. A run with no jobs has no job logs, so every log-based review
method in this corpus sees nothing at all.

## The cause

The workflow file at those two commits carried **nested** merge-conflict markers - a conflict inside a conflict:

```
 43| <<<<<<< HEAD
 44| <<<<<<< HEAD
 45| =======
 46| >>>>>>> origin/main
 47|         uses: actions/checkout@v7
 ...
 51| <<<<<<< HEAD
 52| =======
 53|         uses: actions/checkout@v6
 57| >>>>>>> 2ee496ca9b7dd054473e203a6ca2376cfbab3f2f
```

GitHub could not parse the workflow, so it created the run and populated no jobs. The file on `main` today is 2,206
bytes, parses, and has no markers - a later commit repaired it. **For those two commits the blocking gate did not exist**,
and nothing said so.

## Why this class needs its own check

Three corpus surfaces each missed it for a different reason:

| surface | why it missed |
|---|---|
| `conflict-marker-check` | its `paths:` were root-only, so a nested `.github/workflows/*.yml` edit never started it (fixed in PR #1845) |
| `validate_corpus.py` | scans for markers and would catch a bad *stored copy*, but no copy of the broken file was collected |
| log review | a zero-job run has no log to read |

## The gate added

`tools/check_workflow_runnability.py` (CI step + `--self-test`):

* parses every stored `WORKFLOWS/<slug>/latest/workflow.yml` with PyYAML - **fatal** on failure, because a snapshot that
  cannot parse could not have started;
* names every stored run whose `jobs` list is empty - reported, not fatal, because a stored run is history and the
  snapshot may have been repaired since.

Current state: **445 snapshots parse, 0 unparseable**, and **3 stored zero-job runs** are now visible by name
(`discord-bot` 48058483743, `live_tracker` 48165013763, `queue-reaper-selftest` 47993546618). The money-ready runs are not
among them only because those two runs were never collected into the corpus - which is itself the argument for the check
running against the snapshot as well as the history.
