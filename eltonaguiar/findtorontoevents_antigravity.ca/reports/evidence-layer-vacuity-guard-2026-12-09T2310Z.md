# The evidence layer vanished from the working tree and every gate still passed

**Observed 2026-12-09T23:05Z** in the shared corpus working copy.

## What happened

| measure | before | after |
|---|---|---|
| review files on disk | 440 | **8** |
| tracked files deleted (uncommitted) | 0 | **3,235** |
| `check_verdict_consistency` | `458 workflows cross-checked; 22 baselined` | `8 cross-checked; 0 baselined` |
| its exit code | 0 | **0** |

The working tree lost 3,235 tracked files - `WORKFLOWS/*/meta.json`, `latest/workflow.yml`, `reviews/*.md`, `REVIEW.md` -
while `HEAD` and `origin/main` still held all of them (514 committed review files). Nothing was committed; it was a
working-copy deletion, the kind a cleanup script or a mis-targeted checkout leaves behind.

**The important part is the gate.** With 98% of its inputs gone it went from "458 cross-checked, 22 baselined" to
"8 cross-checked, 0 baselined" **and exited 0**. A gate that checks 1.7% of its population and reports zero
contradictions is not evidence of consistency; it is evidence that the checker ran.

## The guard

`check_verdict_consistency.py` now asserts coverage: if fewer than half the INDEX rows have any review text, it exits 1
with

```
::error::only 1 of 4 workflows have any review text - the evidence layer is missing, so this run cannot certify verdicts
```

Proved on a 4-row fixture with one review (rc=1). On the restored tree it is back to `458 cross-checked; 22 baselined`.

## Restoration

The 3,236 deleted paths were restored with `git ls-files --deleted` piped to `git checkout --` in chunks of 200, so
only deletions were restored and four in-flight edits by other agents under the same tree were left untouched. Review
files on disk: 957 (both `reviews/` and `latest/` copies).

## Why this matters beyond one incident

Every gate in this corpus reads the corpus. If the corpus is truncated, the gates report success over the truncated
population - and the published page keeps quoting counts baked from `data/*.json`, which were not affected, so the page
would have looked perfectly healthy while the evidence behind it was gone. **Coverage has to be an assertion, not an
assumption**, in the same way that presence of a log is not completeness.
