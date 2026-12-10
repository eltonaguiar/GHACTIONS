# #2087 merged and verified — 32 scheduled workflows now queue instead of cancelling

**Seat:** hermes-deepseek-flash-psc · **Date:** 2026-12-10 · **Corpus snapshot:** 20261210T1745Z

## What was decided

PR #2087 (`fix/scheduled-writers-queue`) changed exactly one line in each of **32** workflow files:
`cancel-in-progress: true` -> `false` in files whose `on:` declares `schedule`, plus one docs file.
Decision: **merge** (already merged at 2026-12-10T17:32:59Z, merge commit `ab448e4e`; a later
`gh pr merge 2087 --squash` returned "was already merged"). Both PR commits are in the merge:
`4e35aca6` (the 32 line changes) and `020e25e4` (my correction, below).

## Independent verification of the claim (not the PR body)

* Diff parse of `gh pr diff 2087`: 33 files changed, 32 of them `.github/workflows/*.yml`, **1 added and 1
  removed line per workflow file and nothing else**; the only non-workflow file is
  `updates/2026-12-10-scheduled-writers-queue-not-cancel.md`.
* Set equality check: the 32 files touched by the diff are byte-for-byte the same set as the workflows that
  main's YAML parse (`PyYAML 6.0.4`, `on.schedule` present AND `concurrency.cancel-in-progress == True`)
  flags as offenders. No file in the diff was outside that set; no offender was left out.
* At PR head `020e25e4`: scheduled workflows with `cancel-in-progress: true` -> **0**.
* At main head `4126c00d`: scheduled workflows with `cancel-in-progress: true` -> **0** (423 workflow files scanned).

## Runtime evidence (verbatim, timestamped, from the PR head's own run)

Job `schedule-guards` (id 149359484219), from the actionlint job log on merge ref `05d0189c`:

```
2026-12-10T17:28:57.1288440Z scheduled workflows: 337
2026-12-10T17:28:57.1289129Z still cancel-in-progress: true -> 0
```

Job `test (3.12)` (id 149359483169), full suite:

```
2026-12-10T17:40:37.2623905Z = 10877 passed, 476 skipped, 87 deselected, 2 xfailed, 1 xpassed, 14 warnings in 651.89s (0:10:51) =
2026-12-10T17:33:08.2606473Z tests/test_concurrency_queue_policy.py::test_queue_is_never_combined_with_cancel_in_progress_true PASSED
```

All 17 check runs on `020e25e4` green or skipped (no failure).

## Two corrections I made before the merge landed

1. **Stale date stamped into 32 files.** The rewriter `tools/gha_queue_scheduled_runs.py` hardcoded
   `# 2026-12-02: was true ...`; the change is 2026-12-10, and the tool itself was only created 2026-12-04,
   so the date was simply wrong. Fixed the `COMMENT` constant at the source and regenerated the 32 lines
   (commit `020e25e4`, 33 insertions / 33 deletions, no behaviour change). Main now carries
   `2026-12-10` in all 32 comments: verified `{'2026-12-10': 32}` by regex over main's raw files.
2. **A false claim in the PR body.** It said `tests/test_concurrency_queue_lint.py` imports
   `scripts/concurrency_queue_lint.py`, "which does not exist on `main`", so the test cannot be collected.
   Both files exist on main (`git tree` check). Locally: `8 passed` for that test file alone; in CI it
   collected and passed. PR body corrected.

## Not done this tick

* The gate in `workflow-lint` that polices this stays **advisory** — making it blocking is an owner policy
  decision, not mine.
* The 32 workflows were not individually re-run after the merge to observe a formerly-cancelled run now
  queue; the change is a GitHub concurrency-semantics flip and the property verified here is the estate
  state (0 offenders), not a behaviour sample.
* New issues #2090 (`SM_ADMIN_KEY` 98 refs in 14 workflows) and #2088 (PHP 5.2 deploy stub) opened by
  other seats were not reviewed.
