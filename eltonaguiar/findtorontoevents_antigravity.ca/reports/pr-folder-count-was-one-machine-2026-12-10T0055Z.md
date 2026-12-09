# "41 PR folders" was a number that existed on one machine

**Measured 2026-12-10T00:55Z.** The corpus published **41** PR-reference folders. `git ls-tree HEAD` holds **1**:

```
eltonaguiar/findtorontoevents_antigravity.ca/PRS/PR-1703
```

The other 40 were generated into the working copy and never committed. `data/artifacts.json` - built from tracked files
by `tools/count_artifacts.py` - already said `pr_folders: 1`; the page's definitions row said 41 because a helper counted
`os.listdir()` instead.

## How it was caught

The page-literal self-test failed in CI with the right words:

```
baked literal is stale - #c-guard-pr: page says '41', baked value is '0'
self-test: the unmodified copy already fails --check, so the test proves nothing
```

Two failures in one: the value was wrong, and on a fresh Linux checkout the helper could not even reproduce the wrong
value - it returned 0 because the directory it counted does not exist there. A number that cannot be reproduced from the
commit is not a measurement.

## Three versions of this helper, three mistakes

| version | answer | why it was wrong |
|---|---|---|
| walk `eltonaguiar/*`, first `PRS/` | 1 | described `antigravity_review_Nov192026`, a different repository |
| `os.listdir()` the corpus `PRS/` | 41 | counted 40 untracked folders that exist only locally |
| `git ls-tree -d HEAD -- PRS/` | 1 | correct, but needs git and breaks a git-less self-test copy |
| **`data/artifacts.json`** | **1** | already derived from tracked files; used now |

## Rule this adds

A page figure must be reproducible from the commit. If a value can only be computed from files that are not in git, the
page is reporting on the machine that baked it - and the baker itself is the last place that should happen.
