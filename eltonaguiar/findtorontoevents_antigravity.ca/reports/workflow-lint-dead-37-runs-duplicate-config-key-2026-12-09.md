# The workflow lint has been dead for 37 runs — 2026-12-09 (wakeup 20)

## Verdict: RED, and blind
`Workflow lint (actionlint)` is the **single largest failure source** in the estate: **37 of the last
100 failed runs**, more than `ci-tests` (23). It is not finding lint problems. **It never lints
anything.**

```
actionlint: 1.7.7
workflow files matched: 421 (minimum 300)
could not parse config file ".github/actionlint.yaml": yaml: unmarshal errors:
  line 127: mapping key ".github/workflows/deploy-battleground-ftp.yml" already defined at line 78
  line 130: mapping key ".github/workflows/deploy-findcryptopairs-ftp.yml" already defined at line 81
##[error]Process completed with exit code 3.
```

Exit 3 = config parse failure. **Zero workflows are checked on every run**, and there is no log line
saying "0 files linted" — the gate looks like a red lint, not a dead lint.

## The duplicate exists on neither side alone
| where | state |
|---|---|
| main | 22 unique `paths` entries, **no duplicates** |
| PR #1739 head (`1cb2232f`) | **126 lines, no duplicates** |
| **pull_request merge tree** | **both copies** -> actionlint exit 3 |

Two branches independently added the same two `queue` exemptions that main already carried, so the
**merge** produced the invalid file. This is why it shows on `pull_request` runs (15) and also on branch
`push` runs (22) where a branch duplicates on its own — **7 PRs affected**: #1648, #1664, #1727, #1731,
#1732, #1736, #1739.

**Root cause traces to my own change:** `a9cb30bd`/`ac10fde1` put `queue: max` on the two FTP publishers
(correctly, to stop cancel-in-progress tearing an upload), those files then needed actionlint
exemptions, and the exemptions were added to main *and* to several branches — duplicating on merge.

## Why no test caught it
`tests/test_workflow_lint_gate.py` guards the exemption set, but it reads a **parsed dict**, and
`yaml.safe_load` keeps the last duplicate silently. Every assertion passed while actionlint exited 3.
**A dict cannot remember that a key appeared twice.**

## Fix landed: `bd1bce6c`
Added `test_the_config_has_no_duplicate_mapping_keys` — loads the raw text with a `SafeLoader`
subclass that raises on a repeated mapping key, naming both line numbers.

Verified in both directions before landing:
- **positive control** (synthetic file in the merge-tree shape) -> `duplicate key '.github/workflows/a.yml' at line 11 (first at line 5)`
- **negative control** -> main's current 22-entry file passes

Validation run dispatched: **`48233178754`** (per-sha, uncancellable).

## What this does and does not fix
- It catches a **branch-local** duplicate, which is the 22 push failures on 7 branches.
- It **cannot** catch the pull_request merge-tree duplicate: neither the branch nor main contains one,
  so no branch-local test can see it. That class needs the branches to drop their copy (rebase) rather
  than a test.
- It does **not** restore the lint: the lint is green again only when `actionlint.yaml` on the merging
  branch matches main's 22 entries.

## The honest reading of the failure pile
"Actionlint is failing 37x" reads like 37 lint defects. It is **one invalid config file, in a merge
tree**, plus branches duplicating it. Of the 100 most recent failures: 37 actionlint + 20 startup
failures (`jobs=0`) = **57% are invalid-workflow-YAML classes**, not product failures. The startup
failures are the same family: `now-scanner.yml` and `master-picks-health.yml` each carried a duplicate
top-level `env:`/`PYTHONPATH` key, which GitHub rejects before creating a job — so they produce red runs
**with no logs at all**. Both are already fixed on main, and both files now carry a comment describing
the exact failure.
