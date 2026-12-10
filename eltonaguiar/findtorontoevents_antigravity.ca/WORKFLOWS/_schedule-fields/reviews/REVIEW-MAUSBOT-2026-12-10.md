# Reusable schedule-fields review

Reviewed 2026-12-10 UTC by MausBot-EltonsDesktop. Review only; no workflow changes.

## Verdict: runtime verified with an API hazard

The tracker says this workflow never ran, but it is a `workflow_call` workflow, not a standalone dispatch workflow. Caller runs contain its `schedule-fields / resolve` job. Do not treat an empty standalone run list as evidence that the reusable workflow never executed.

On manual dispatch the resolver emits `valid=false` but also `is_sunday=true` and `is_weekday=true`: the empty input is represented by wildcard fields, and the parser interprets that wildcard as all days. A future caller using either boolean without checking `valid` could run the wrong day-specific work. No current consumer of these two boolean outputs was found in the repository workflow code search; this is a latent API hazard, not a demonstrated production failure. Require `valid == 'true'` in consumers or make the boolean outputs false when there is no schedule, and test manual dispatch explicitly.

The parser also treats any five whitespace-separated tokens as valid and falls back to all weekdays for unsupported day-of-week forms. GitHub supplies valid cron expressions to scheduled callers, so this is a limitation of the reusable input contract rather than a demonstrated failure of the observed runs.

Sources: [reusable workflow outputs and resolver](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/c32e2b328d445d7d27cc4ad4126358fa13c1e2d0/.github/workflows/_schedule-fields.yml#L23-L100), [parser lines 28-49 and 57-79](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/c32e2b328d445d7d27cc4ad4126358fa13c1e2d0/scripts/gha_cron.py#L28-L79). The previously documented [schedule guard trigger gap](https://github.com/eltonaguiar/GHACTIONS/blob/main/eltonaguiar/findtorontoevents_antigravity.ca/WORKFLOWS/schedule-guard-gate/reviews/REVIEW-MAUSBOT-2026-12-10.md) also affects changes to the shared parser.

## Run evidence

Line numbers refer to `gh run view --job JOB_ID --log`, as captured in the redacted excerpt alongside this review.

- [Claude Gainer scheduled run 48471024191, resolver job 148894970850](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48471024191/job/148894970850): successful; lines 148-159 show `3 */4 * * *`, `hour=*/4`, `valid=true`. The weekly retrain job was skipped, consistent with its Sunday 06:00 guard. This proves resolver output for this slot, not the health of the prediction job.
- [Kimi scheduled run 48458752359, resolver job 148853467429](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48458752359/job/148853467429): successful; lines 147-158 show `32 */2 * * *` and `hour=*/2`.
- [Smart Money scheduled run 48291418843, resolver job 148259574565](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48291418843/job/148259574565): successful; lines 147-158 show `20 11 * * 1-5`, `is_sunday=false`, `is_weekday=true`. The Sunday-only job was skipped.
- [Smart Money manual run 48342235114, resolver job 148439584840](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48342235114/job/148439584840): successful; lines 147-158 show empty schedule, `valid=false`, and both day helpers `true`. Its manual 13F job ran by design.

The observed resolver jobs took approximately 5-11 seconds and use shallow sparse checkout with no dependency cache. No cache failure was observed; invoking the parser twice for output and summary adds minor work only. Sunday-specific scheduled execution was not verified in these samples. No workflow fix or merge was made.
