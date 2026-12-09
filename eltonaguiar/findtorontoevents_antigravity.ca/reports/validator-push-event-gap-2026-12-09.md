# One push in fifteen produced no validator run — the gate can silently not run

Observed 2026-12-09T20:33Z. After pushing `75a52f52` (three new review documents, `data/reviews.json`, `index.html`,
`readme.txt`) I checked CI before claiming anything and found **no run for that commit**.

## What was ruled out, in order

| check | result |
|---|---|
| push landed? | `origin/main == 75a52f52`, `rev-list --count HEAD...origin/main` = `0 0` |
| did the commit touch filtered paths? | yes — `index.html`, `data/**`, `eltonaguiar/**/WORKFLOWS/**` all match `on.push.paths` |
| is the workflow armed? | `/actions/workflows/validate-corpus.yml` → `state=active`, id 446513132 |
| was the push event delivered at all? | yes — `pages-build-deployment` ran for the same SHA at 20:33:30Z |
| does the tree pass? | yes — manual `workflow_dispatch` on the same head produced run **48400447636**, completed **success** |

## Frequency

Across the 15 most recent commits, **14 produced an automatic push run** and one (`75a52f52`) produced none. The
one that produced none is covered by the dispatch, so `0/15` commits are unvalidated — but only because a human
noticed.

## Why this matters more than the run itself

Every gate in this corpus is a `--check` inside that workflow. A push that creates no run means **no gate ran**,
and a reader looking at the repository sees... nothing. No red badge, no failed check, no annotation. The absence
of evidence is indistinguishable from evidence of passing unless someone asks "where is the run?" — which is
exactly the mistake the corpus documents in its own reviews.

## Mitigations, in order of cost

1. **The 05:41 daily cron already covers it** — every tree gets validated once a day regardless of events.
2. `workflow_dispatch` at the same head proves the tree, as here.
3. If this becomes frequent, add a scheduled delta check that counts commits on `main` since the last successful
   run and fails when any commit has no run. That is a gate about the gate, and it is the only way an absence
   becomes visible without a human looking.

## Rule

"No run" is **unknown**, never pass. Quote CI for a commit only after confirming that a run for that SHA exists —
`gh api /repos/…/actions/runs | grep <sha>` is the check, and it takes one call.
