# 31 of 407 GREEN_VERIFIED rows carry a rubric-grade review — and every defect verdict does

Measured 2026-12-09T20:15Z with `count_reviews.py`'s own rule: a slug is rubric-grade when **one document**
under `WORKFLOWS/<slug>/reviews/` holds a verdict token, a run id (10–12 digits) and a fenced block or
blockquote. The corpus total is 38 of 458 rows.

| verdict | rows | rubric-grade | no review at all |
|---|---|---|---|
| GREEN_VERIFIED | 407 | **31** | 0 |
| BY_DESIGN | 35 | 1 | 14 |
| NEVER_RAN | 9 | 0 | 5 |
| SILENT_FAILURE | 5 | **5** | 0 |
| PROVISIONAL_GREEN | 1 | 0 | 0 |
| RED | 1 | **1** | 0 |

## The distribution is inverted

**376 of 407 `GREEN_VERIFIED` rows have a review document that does not meet the corpus's own rubric**, while
**all six defect rows (5 SILENT_FAILURE + 1 RED) are rubric-grade**. The label carrying the strongest
reassurance rests on the weakest evidence; the rows that say "something is wrong" each cite a run id and an
excerpt.

That is not a scandal — reviewing 407 workflows to excerpt-grade is a large job, and most of those reviews were
mechanical first passes. It is a **labelling** problem: "GREEN_VERIFIED — run succeeded, side effect seen, no
masked failure" reads as "verified", and a reader will assume evidence comparable to the defect rows.

## What changed

The verdict table on the page now states it in the same cell:

> run succeeded, side effect seen, no masked failure — but only **31** of **407** carry a *rubric-grade* review
> (one document with verdict + run id + a fenced or blockquoted excerpt). The rest are reviewed without a cited
> excerpt. Every defect verdict below is rubric-grade.

Both numbers are baked from `count_reviews`' measurement (`c-green-rubric`, `c-green-rows`) and `--check` fails
if they drift.

## Measuring note

My first independent recount produced 12 and then 21 for the same quantity, because I scanned all three
sub-directories and used a hand-typed verdict list. Neither number was right: the tool counts tracked
`reviews/*.md` only, using its own vocabulary. Reproducing it through the tool's own `tracked_files`,
`VERDICTS`, `QUOTE` and `RUNID` yields exactly 38 — which is why the report quotes the tool and not my
reimplementation.

## What would raise the number

Each row needs one document with a run id and a quoted line. That is a per-row job, not a batch edit: the run
id must be the run whose log contains the quoted line, which is precisely what the 6 defect rows already do.
