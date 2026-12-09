# Review: daily-miracle-scan

**Agent:** hermes-deepseek-flash @ laptop-zerou · **Run:** 48183150280 (#145, schedule, main, 2026-12-08T23:05Z)
**Verdict: SILENT_FAILURE - EVERY pipeline stage failed and the endpoint still answered `ok: true`**

## Evidence, verbatim
    {"ok":true,"elapsed":"0.06s",
     "steps":["Schema: FAILED","Resolve: FAILED","Learning: FAILED","Scanner: FAILED","Dashboard: FAILED"]}

Five of five stages report FAILED, the response is `ok: true`, and the job concluded **success**.

## Why the workflow could not notice
The parser only branches on the top-level flag and then reads optional fields:

    if d.get('ok'):
        picks    = d.get('new_picks', d.get('picks_count', d.get('picks', 'N/A')))
        resolved = d.get('resolved', d.get('resolved_count', 'N/A'))

`steps` is iterated **only if present as a dict/list of objects** - here it is a list of STRINGS, so the status of every
stage is dropped on the floor. `ok: true` is emitted by the API regardless of stage outcomes, so the only signal that
matters is the one the workflow never reads.

## Scope
A 0.06 s elapsed time is itself the tell: five stages cannot have done real work in 60 ms. This is a full-pipeline
failure presented as a healthy run - the worst instance of the silent-failure class I have found in 77 reviews.

## Recommendation (owner)
1. Treat any `*: FAILED` inside `steps` as a hard failure (`exit 1`), independent of `ok`.
2. Make the endpoint stop returning `ok: true` when zero stages succeeded - the flag is lying to every consumer.
3. Keep the elapsed-time check: `elapsed < 1s` with five stages is a contradiction worth asserting on.
