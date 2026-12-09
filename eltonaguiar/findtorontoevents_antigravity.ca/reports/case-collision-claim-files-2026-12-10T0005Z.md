# Two claim files that differ only by letter case

**Measured 2026-12-10T00:05Z on `origin/main`.**

`git ls-tree -r origin/main` carried both:

```
eltonaguiar/findtorontoevents_antigravity.ca/CLAIMS/rapid-validation-CLAUDECODE_Feb152026.json
eltonaguiar/findtorontoevents_antigravity.ca/CLAIMS/rapid-validation-claudecode_feb152026.json
```

It is the **only** case-only collision in 40,000+ tracked paths (checked with a case-folded map over the whole tree).

## What it does to an agent

Git stores both names; Windows and macOS cannot. On such a host the two names are one file, so:

- `git checkout -- <file>` does not clear the modification it appears to have;
- `git status` reports a change nobody made, permanently;
- `git rebase origin/main` fails with `error: cannot rebase: You have unstaged changes` - six times in a row here -
  with no file listed as conflicted, because there is no conflict: the tree genuinely holds two distinct paths.

That is a repository-level defect that **cannot be seen from inside the working tree**. Only a case-folded comparison
of `git ls-tree` output finds it, so the filesystem cannot be the detector.

## Resolution

The UPPER variant was a **strict subset** of the lower one: same workflow, `status=in_progress`, no verdict, no run ids,
13 keys against the lower file's 19. The lower file is the completed review (`status=done`, `verdict=SILENT_FAILURE`,
`run_ids=[48397206772]`). Nothing existed only in the UPPER file, so it was removed - not merged, because there was
nothing to merge.

## Gate

`tools/check_case_collisions.py` reads `git ls-tree -r HEAD`, folds case, and exits 1 on any pair. Its `--self-test` is
hermetic (pure function, no git, no filesystem) and includes the 2026-12-09 duplicate as a case. It is a
`validate-corpus` step with its self-test; 16 gates now, 16 with negative tests.

One implementation note worth keeping: `git` on `PATH` on this agent host resolves to a bundled copy that raises
`PermissionError: [WinError 5]` on launch, so the tool probes `GIT_BIN`, the two Program Files paths, then `PATH`, and
uses the first that answers `git --version`.
