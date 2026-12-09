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

## What the next run must show

1. A commit touching a nested `.json` starts this workflow (proves the filter).
2. Its log prints `OK - no conflict markers in tracked files.` on a clean tree.
3. A branch carrying a deliberate marker produces `::error::Unresolved merge conflict markers found in tracked files:`
   with the file path, and the job exits 1.
