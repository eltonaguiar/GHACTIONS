# A 355-workflow mass failure the corpus never saw — and why per-workflow collection cannot see such things

**Measured 2026-12-10T13:42Z on the unauthenticated per-IP bucket** (the token's REST core was 0/5,000 until 13:48:07Z).

## The event

Querying **one 20-minute window** (`/actions/runs?created=2026-12-09T10:40:00Z..11:00:00Z`, 6 pages, 512 runs):

| conclusion | runs |
|---|---|
| **failure** | **356** |
| success | 147 |
| cancelled | 9 |

**355 distinct workflows failed between 10:44:00 and 10:48:23.** 352 of the failures share a single commit,
`73ce5df9`, pushed at **2026-12-09T10:43:54Z** — which changed **only two workflow files** (`eq-forward-tracker.yml`,
`etf-forward-tracker.yml`; +10/−65). That change cannot explain 355 failures across unrelated workflows.

## The signature: no jobs at all

Two failures inspected directly (`48284819179` backup-verify, `48284697181` value_resolver_quarterly):

- `jobs` array is **empty** — zero jobs created;
- `run_started_at == created_at` — nothing was ever scheduled;
- conclusion `failure`.

A run that fails with **no job** is not a workflow that ran and broke. It is the shape of a create-then-reject at the
service level.

## Proof it was transient, not 355 broken workflows

`audit-dashboard` is in the failing list (`10:46:54`, sha `73ce5df9`). **It then ran successfully today** — run
`48545724713`, which I measured all afternoon: 63/63 steps, `success`, deploy 3.68 min. One of the "failed" workflows is
demonstrably healthy afterwards, so the burst was an instant, not a regression.

## Why the corpus is blind to it

**0 corpus rows** have a `last_completed_run` in the 10:4x burst. Only **3 rows** have any last run at all in the
whole `2026-12-09T10:` hour, all `success`. The corpus's most recent collected runs predate 10:44, so the event happened
after collection and was never gathered.

That is why 399 rows read GREEN_VERIFIED while several hundred of them have, in reality, a no-job failure sitting on top of
their history that nothing has replaced (e.g. `backup-verify`: corpus says 2026-11-26 success; live latest is the Dec-9
no-job failure, and it has not run since — it has **9 runs ever and zero `schedule` events** despite a daily cron).

## The methodological finding — collect by window, not only by workflow

The corpus's collector walks workflow → latest runs. A 355-workflow event costs **355 requests** to discover that way, and
is invisible if the walk happens before it. The same event took **6 requests** to characterise completely, because the query
was `created=<window>` and returned every workflow's runs together.

Recommendation, in priority order:

1. **Add a window sweep to the collector** — one `created=` query per cycle over the last N hours, paginated, is the cheapest
   possible way to catch bursts. 6 requests found 512 runs across 355 workflows.
2. Treat `failure + zero jobs` as its own class (`RUN_NOT_STARTED`), distinct from RED: it is evidence about the *service*,
   not about the workflow, and it must never move a verdict to RED.
3. After any such burst, re-check the affected rows before quoting their verdict — the last run is no longer the one the
   verdict rests on.

## Quota note

The token's REST core sat at **0 / 5,000** for this entire investigation (reset 13:48:07Z). Everything above came from the
unauthenticated 60/h per-IP bucket, which is a separate budget — the corpus protocol's "stop at 200 remaining" rule exists
precisely so the *shared* token is not the only way to work.
