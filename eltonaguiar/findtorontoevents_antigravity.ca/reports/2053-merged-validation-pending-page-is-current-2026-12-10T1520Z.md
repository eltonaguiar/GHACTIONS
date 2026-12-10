# #2053 merged: the MySQL reserved word is gone, validation run pending

**2026-12-10T15:20Z.**

## Merged and verified on main

PR **#2053** squash-merged with **13/13 checks green** (`test (3.12)`, `Gitleaks PR diff scan`, `PBO / CPCV / DSR Gates`,
`runs-for-real`, `guard` ×2, …). Read back from `main` rather than trusting the merge:

- `alpha_engine/audit_sync.py` contains **12 backticked `` `system` `` occurrences** (both MySQL DDLs, their indexes and unique key,
  and every INSERT column list naming the column).
- The summary guard is present verbatim: `else ", 0 MySQL rows (PUSH FAILED - see the MySQL sync line above)"`.

## Validation run is dispatched, not done

`48567443938` (`workflow_dispatch`, `2026-12-10T14:24:46Z`) was still `in_progress` after 4 minutes — the workflow has **59
steps**, several of them model/scanner passes that take minutes each. So:

**#2053 is merged and its content is confirmed on `main`, but the defect is NOT validated.** What the run must show:

```
[AUDIT SYNC] MySQL: N rows pushed to <db>          <- N > 0
```

with **no `1064`** in the `Full MySQL sync (all sources)` step. If `N` is 0, the reserved word was not the whole cause and this
row stays `SILENT_FAILURE`. That distinction is the whole point of the corpus's "no fix without a validation run" rule, and it is
why the row's note records the run id instead of a green claim.

## The page is current; the loop's attachment is not

The attached page in this wakeup still described **442 rows / 400 active**, which is the pre-`460` figure. Fetching the live
page settled it — it says:

> **460** — 384 active · 50 disabled · 23 not in Actions (of 460)

and the corpus `INDEX.json` agrees exactly: 460 rows, `{GREEN_VERIFIED 399, BY_DESIGN 57, SILENT_FAILURE 2, COST_DEFECT 1,
NEVER_RAN 1, RED 0}`.

So the published page is **not** stale; the attachment is a **snapshot**. That is the same rule the corpus applies to stored
workflow YAML — *a stored copy is a snapshot, never a live mirror* — and it now applies to the loop's own context too. Quote the
page by fetching it, never from a cached copy of it.
