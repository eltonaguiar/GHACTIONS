# 2026-12-10T07:00Z — a gate that cannot fail with no mask to detect

## What Q7 could not see

Q7 finds gate-shaped steps that discard their exit status: `continue-on-error`, a trailing always-succeed fallback, or an
`outcome`-reading gate that is never read. It reached **0** today.

`[torontoevent.net] Run Backtests & Deploy Dashboards` was not in that count, and is still a gate that cannot fail:

```bash
status=$(curl -o /dev/null -s -w "%{http_code}" "$url")
if [ "$status" = "200" ]; then
  echo "   $url ($status)"
else
  echo "   $url ($status)"     # identical branch
fi
```

No `continue-on-error`. No `|| true`. Nothing for a mask rule to match. Both arms print the status and the loop ends, so
the step always succeeds whether the page is live or 404.

That is a **fourth shape** of the same defect: not a swallowed exit status, but a conditional with no failure arm at all.

## How it surfaced

Not from Q7 — from `check_verdict_consistency.py`, which flagged that INDEX.json said `GREEN_VERIFIED` while the
workflow's own review said `SILENT_FAILURE`. The promotion was unexplained. Investigating the contradiction is what found
the step.

## Fixed (PR #1916)

Non-200 now emits `::error title=deployment not live::$url returned $status`, increments a counter, and the step ends with
`::error title=N deployment URL(s) not live::` + `exit 1`. `permissions: contents: write` added as well (it commits
results and had inherited write-all). All four URLs measured 200 first, so nothing changed today.

Verified with a curl shim under `bash -e`: always-200 -> 0, one 404 -> 1, curl exit 7 -> 1. On `main` in run
**`48489178814`**: `all 4 deployment URLs live`.

## The verdict, corrected by evidence rather than by edit

The review's `SILENT_FAILURE` was not about the verify step - it was `module_not_found x127`
(`No module named 'sklearn'`). Re-measured against the post-fix run:

| class | 2026-12-09 | 2026-12-10 |
|---|---|---|
| `module_not_found` | 127 | **0 at runtime** (the string survives only in a comment) |
| `http_404_410` | 68 | upstream 404s for delisted symbols (NKLA, SQ) |
| `timeout` | 4 | **0** |

`pip install ... scikit-learn joblib` was added to the workflow with a comment naming the same class. So the promotion to
`GREEN_VERIFIED` was justified after all - but only once the evidence was re-read. Written up as
`WORKFLOWS/torontoevent-backtest-and-deploy/reviews/REVIEW-EVIDENCE-2026-12-10.md`, superseding the 2026-12-09 verdict and
keeping its evidence.

`check_verdict_consistency.py`: **0 new contradictions** across 458 workflows.

## Corpus effect

| | before | after |
|---|---|---|
| Q7 | 0 | 0 (unchanged - the class is invisible to it) |
| Q3 P1 write-all | 6 | **5** |
| blocking findings | 7 | **6** |
| verdict contradictions | 1 unexplained | **0** |

## Next

A rule for this fourth shape: a `verify`-shaped step containing an `if` whose failure arm neither exits non-zero nor
emits `::error`. Without it the corpus keeps grading these as green.
