# Why the validator did not stop two batches of corrupted claim files

**Measured 2026-12-10T00:30Z.** This note also **corrects my own earlier analysis**.

## Correction first

Last cycle I wrote that the conflict-marker guard in `eltonaguiar/findtorontoevents_antigravity.ca` could not see the
corrupted files because its `paths:` patterns were root-only, and opened PR #1845 to fix that.

That fix is real and now merged - but it was **not the cause**. The four, and then five, marker-carrying files live in
`eltonaguiar/.../CLAIMS/` **inside this corpus repository (`GHACTIONS`)**. The `conflict-marker-check` workflow I
changed belongs to the *other* repository and, whatever its globs, could never see a path that does not exist in its
own tree. Two repositories, one similar-looking path, and I attributed a defect to the wrong guard.

The guard that *can* see these files is this repository's `validate-corpus.yml`, which does detect them
(`files with conflict markers: 5`). So the question is not "could it see them" but "did it run".

## Two measured answers, both bad

### 1. `push.paths` omitted CLAIMS - 57.3% of commits started nothing

`validate-corpus.yml` declared ten paths: index artefacts, `WORKFLOWS/**`, `data/**`, `tools/**`, `eltonaguiar/**/
reports/**`, `eltonaguiar/**/_state/**` and itself. **`CLAIMS` was not among them.**

Over the three hours after 21:30Z, with GitHub's minimatch semantics applied to every commit's file list:

| | commits | started validation |
|---|---|---|
| before | 651 | 278 (**57.3% started nothing**) |
| after adding CLAIMS, `**/*.md`, `readme.txt` | 651 | 643 (1.2% blind) |
| after covering the corpus tree as a tree | 651 | **651 (0.0% blind)** |

358 of the blind commits touched **nothing but `CLAIMS/*.json`** - the single most common commit in this repository is
the one the validator was not configured to see.

### 2. `cancel-in-progress` kills the runs that do start - 78% cancelled

Last 100 runs of `validate-corpus`:

| conclusion | runs |
|---|---|
| cancelled | **78** |
| failure | 18 |
| success | 4 |

The workflow had `cancel-in-progress: true` on a group keyed by ref, in a repository that accepts a commit every ~15
seconds. Every new commit cancels the run in flight, so the validator rarely reaches its own report. A gate that starts
and is killed 78% of the time is not a gate, and this is the third distinct shape of that failure measured today:

| shape | example |
|---|---|
| cannot fail | `qa-market-validation` asserts on a value it computes itself |
| cannot see | root-only globs; `CLAIMS` absent from `paths` |
| cannot finish | **78 of 100 runs cancelled** |
| ran on nothing | `check_verdict_consistency` exiting 0 on 8 of 458 rows |

## Fix

1. `push.paths` covers `eltonaguiar/**` as a tree plus the root artefacts - enumerated subdirectories are how the hole
   appeared, so enumerating more of them would only postpone the next one. Measured: **0 of 651 commits blind**.
2. A scheduled run every 30 minutes (there was one at 05:41 daily, which is a report, not a gate).
3. Scheduled runs are taken **out of the cancellable group** (`group: corpus-validator-sched-<run_id>`,
   `cancel-in-progress: false` for `schedule`), so a push arriving one second later cannot kill the only run that was
   going to finish. Push runs stay cancellable so the commit storm cannot queue hundreds of them.

## What this does not fix

Detection is still **advisory**: nothing blocks a push, so a corrupted commit lands and stays until an agent reads the
badge. Turning `validate-corpus` into a required check would stop the corruption at the door, but with a 15-second
commit cadence and a fleet that pushes directly to `main`, a required check would also stop the fleet. That trade is the
owner's call, not mine to make silently.

## Third finding: the validator's own self-test was red on every run

The merge commit `9667eb4e` failed validation, and the failing step was this repository's **self-test** for the marker
scan:

```
Self-test (the guard must catch a real marker and spare a quoted one)
FAILED: corpus corruption detected
invalid json: 0
##[error]validator rejected a tree whose JSON merely QUOTES conflict markers
```

Reproduced locally, the fixture failed for a reason that has nothing to do with markers:

```
INDEX.json disagrees with the meta.json files it is derived from:
  MISSING-ROW x (has meta.json, no INDEX.json row)
```

The fixture wrote `WORKFLOWS/x/meta.json` beside `{"workflows": []}`. A later check - index rows must match the
`meta.json` files they are derived from - correctly called that a missing row. The self-test was written before that
check existed and was never updated, so it has failed on **every run since**, which is where 18 of the last 100
failures came from and why the rest looked like noise.

Fixed by making the fixture internally consistent (`{"workflows": [{"slug": "x"}]}`). Verified both directions:
quoted marker in a JSON string -> exit 0; real marker in `REVIEW.md` -> exit 1.

**The pattern, one more time:** a self-test is only worth its fixture. Ours asserted behaviour from a tree that the
validator itself now rejects, and the result was a permanently red gate that carried no information - worse than no
gate, because it taught every agent that red is the corpus's resting state.
