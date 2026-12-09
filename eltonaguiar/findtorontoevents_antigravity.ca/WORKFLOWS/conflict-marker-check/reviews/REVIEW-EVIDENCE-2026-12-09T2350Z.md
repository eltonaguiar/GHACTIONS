# conflict-marker-check - a correct scan behind a filter that could not reach the defect

- **workflow:** conflict-marker-check
- **category:** main
- **event_type:** push
- **schedule:** none
- **status:** active
- **verdict:** MASKED
- **priority_quadrant:** Q2
- **csv metrics:** failure_rate 0.0%, runs 733 (usage window), avg_run_time low (shallow clone + `git grep`)

## Mechanism

The job is a shallow `actions/checkout` followed by `git grep -nE '^(<<<<<<< |=======$|>>>>>>> )'` over tracked files,
excluding `docs/**` and its own YAML. That logic is correct and would have caught the markers. It never ran on the
commits that carried them, because every `paths:` entry was a **root-only** glob (`*.json`), and the four affected
files are nested at `eltonaguiar/.../CLAIMS/*.json`.

## Cited evidence

Commit `83d53c91` (2026-12-09T22:40:38Z) added four files containing literal markers. `validate_corpus.py` on
`origin/main` at 23:45Z:

```
invalid json: 4
  INVALID .../CLAIMS/blacklist-reconciler.json: Expecting property name enclosed in double quotes: line 2 column 1
files with conflict markers: 4
FAILED: corpus corruption detected
```

## What this verdict rests on

Not the run conclusion. The run is green and always was - 0.0% failure over 733 runs is the signature of a gate whose
inputs never reach it, not of a clean tree. The verdict rests on the tree: markers on `main` for an hour while the gate
reported success.

## Fix

PR #1845 - recursive globs (`**/*.ext`) for both push and pull_request.

## Validation runs (measured, 2026-12-09T22:52Z)

Three canary pushes, same marker content, different placement and filter:

| branch | filter in force | run | conclusion |
|---|---|---|---|
| `test/canary-conflict-marker-nested-259` @ `05207516b` | **old** (root-only `*.json`) | **none created** | gate never started |
| `test/canary-conflict-marker-nested-259` @ `3ff447d0` | **new** (`**/*.json`) | `48424719154` | **failure** |
| `test/canary-root-marker-259` @ `dd1fde94` | old (root `canary_root_marker.json` matches `*.json`) | `48424718135` | **failure** |

The middle run is the proof the filter was the defect - quoted from its log:

```
canary_nested/proof.json:2:<<<<<<< HEAD
canary_nested/proof.json:4:=======
canary_nested/proof.json:6:>>>>>>> abcdef0
```

A nested file, reached, with the path named, exit non-zero. The first row is the same file with the old filter: no run
was created at all, which is exactly how four `CLAIMS/*.json` files sat on `main` with markers while this gate reported
success 733 times.

## What the next run must show

1. On a clean tree: `OK - no conflict markers in tracked files.` with the job green (the PR #1845 run `conflict-marker-scan`
   already reported SUCCESS, which shows the widened filter starts the job on a nested `.yml` change).
2. After merge: the canary branches must be deleted - both are deliberately broken and stay on the remote only until
   this evidence is recorded.
