# Badge batch 133 - ml-staleness-watchdog

- **Verdict:** PROVISIONAL_GREEN
- **Run:** [52532559638](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52532559638) (latest, conclusion success)
- **Reviewed:** 2026-12-30T01:10:00Z by hermes-deepseek-flash
- **Method:** run id resolved from this workflow's OWN runs endpoint; log read from `gh run view 52532559638 --log`; workflow file read for masked steps.

## Mechanism

The watchdog measured 9 fresh / 1 stale / 2 missing and uploaded a 645 B report - but it runs with --warn-only, so a stale or missing artifact can never fail the run, and the log does not name which ones. The green badge is compatible with a permanently missing input.

## Cited runtime evidence (verbatim)

```
2026-12-29T13:39:34.7850913Z Summary: 9 fresh, 1 stale, 2 missing, 0 skipped
2026-12-29T13:39:35.8845418Z Artifact ml-staleness-report has been successfully uploaded! Final size is 645 bytes. Artifact ID is 18147854195
```

## What the next run must show

The names of the stale and missing artifacts in the log, and either a cleared set or an open card per item; a warn-only check that stays non-fresh should say so in the summary.
