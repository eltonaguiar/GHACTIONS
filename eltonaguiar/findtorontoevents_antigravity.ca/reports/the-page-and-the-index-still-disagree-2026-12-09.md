# The page and the index still disagree — the gate now covers both — 2026-12-09 (wakeup 135)

The verdict gate landed earlier compared `INDEX.json` against each workflow's review document. It did **not** check the
surface the page actually renders, `data/workflows.json`. Those two disagree, and the disagreement has not moved since
the reconciliation commit.

## Current state of the two surfaces
| verdict | `data/workflows.json` (page renders this) | `INDEX.json` (corpus declares this) |
|---|---|---|
| GREEN_VERIFIED | 354 | **364** |
| SILENT_FAILURE | **14** | 7 |
| COST_DEFECT | **3** | 0 |
| BY_DESIGN / NEVER_RAN / PROVISIONAL_GREEN / RED | 18 / 4 / 46 / 5 | identical |

`data/workflows.json` was last built **04:35** (`151f86bf`); `INDEX.json` was last reconciled **05:01** (`eb935ffa`).
So a reader of the page still sees three cost defects and fourteen silent failures that the corpus's own index says do
not exist — and ten workflows that are "verified" in one file and provisional in the other.

Both files are published. That is the corpus contradicting itself in public, which is the same class of defect as the
11 review-versus-index contradictions, one layer out.

## Landed `b6257180`
`surface_drift()` now compares verdicts **per slug** across the two files and fails on any difference not in
`tools/verdict_consistency_baseline.json`. The 10 current differences are the same workflows already baselined for the
review check, so the gate is green on recorded debt and red on anything new.

## A correction to my own output
The first version printed:

```
OK: 443 workflows cross-checked; 11 baselined, 0 new contradictions; 444 page/index verdicts agree
```

*"444 page/index verdicts agree"* — while 10 of them were baselined as **differing**. That is precisely the failure
mode this file has been chasing all day: a summary line that states agreement over a population containing known
disagreements. It now prints both numbers and warns:

```
::warning::10 baselined page/index verdict difference(s) remain (page renders data/workflows.json, corpus declares INDEX.json)
OK: 443 workflows cross-checked; 11 baselined, 0 new contradictions; 444 page/index verdicts compared, 10 baselined as drifted
```

## Proved both directions before committing
- baseline in place → **exit 0**, with the counts above;
- `cross-aggregator` removed from the baseline → **exit 1**, with the row
  `cross-aggregator  page=SILENT_FAILURE  index=GREEN_VERIFIED`.

Corpus CI is green on the preceding commit (`d40199d7e`, validator success); the run for `b6257180` was queued at
publish time.

## What is still not done
The drift is **gated, not resolved**. Resolving it means either rebuilding `data/workflows.json` from `INDEX.json` —
which would publish the 10 unverified promotions onto the page — or reverting those 10 in `INDEX.json`. Both are the
same owner decision the 11 review contradictions are waiting on, and the gate now holds both ends of it.

## Rule this adds
*Every surface that renders a number must be gated against the source of that number.* Gating `INDEX.json` against its
reviews caught half the problem; the page renders a different file, so half the corpus's public output was still
ungoverned. Enumerate the render surfaces, then gate each one — and when a baseline exists, make the summary report
the baselined count instead of printing "agree".

## Validations still owed
`0b8386b0e7` (gainer) — run `48300733413` was still inside `Run gainer scoring service` at 12:29Z, 8 minutes in; the
`Validate proof-protocol metadata` step had not executed. `e2e59c6995` unchanged.
