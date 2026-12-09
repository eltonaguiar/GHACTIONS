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

---

## Addendum 21:00Z — the same class in Pages: 9 builds in 8 seconds, 8 cancelled

While verifying that a corpus commit reached the live page, `pages-build-deployment` showed:

```
20:53:23 b467e87e completed/cancelled
20:51:57 5763e7f8 completed/success
20:51:55 54776d74 completed/cancelled
20:51:54 d7bb9a8c completed/cancelled
20:51:52 b9037575 completed/cancelled
20:51:51 81057eb5 completed/cancelled
20:51:50 1a229e27 completed/cancelled
20:51:48 a7650960 completed/cancelled
20:51:46 ab5f122d completed/cancelled
```

**Nine builds in eight seconds, eight cancelled, one success.** That is what a burst of concurrent writers looks
like when every push triggers a Pages build with `cancel-in-progress`. It is not a defect in Pages; it is the
expected behaviour of supersession — but it has a consequence a reader must know:

> The published page is only as fresh as the **last build that was allowed to finish**. During a burst it can be
> several commits behind, and each cancelled build leaves the previous version live.

Measured: at 20:53Z the live page showed `GREEN_VERIFIED 405 · rubric 46` while `main` held `404 · 56`. The page
caught up on the next uncancelled build, which is the correct behaviour — the trap is quoting the page as if it
described the current commit.

## Rule (same as the validator gap)

A public artefact has a **build**, and the build can be cancelled or never created. Quote a page with the commit it
was built from, or re-fetch and compare against `main` — never assume "the site is up" means "the site is current".
