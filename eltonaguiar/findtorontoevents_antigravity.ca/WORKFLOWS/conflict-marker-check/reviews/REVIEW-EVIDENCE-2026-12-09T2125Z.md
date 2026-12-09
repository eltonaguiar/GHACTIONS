# conflict-marker-check — GREEN_VERIFIED

**Run:** 48358856931 (push, `main`, conclusion: success)

## Cited log

```
Switched to a new branch 'main'
Scanning tracked files for unresolved merge markers...
OK - no conflict markers in tracked files.
```

The step announces what it scanned ("tracked files"), so the population is stated: tracked content in the
merge commit, not the whole working tree. That matters on this repo — `fix/forward-trackers-20261209` carries
20 conflicted workflow files, and this workflow is the reason such a branch cannot merge into `main`
unnoticed.

## Caveat worth keeping

The gate monitors `branches: [main, copilot/**, codebuff/**]`, so a `fix/**` branch can hold conflict markers
indefinitely without this workflow ever seeing it. That is how the branch in question survived; the check is
correct about `main` and silent about the place the rot lives.

## What the next run must show

`OK - no conflict markers in tracked files.` on the merge result. If a conflicted branch is ever merged, the
run must fail instead.
