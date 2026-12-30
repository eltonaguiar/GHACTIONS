# Badge batch 144 - news-video-healthcheck

- **Verdict:** GREEN_VERIFIED (caveated)
- **Run:** [52323137856](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52323137856) (latest completed success from this workflow's OWN runs endpoint, branch main, event schedule, created 2026-12-28T15:12:02Z = 2026-12-28 10:12:02 EST)
- **Reviewed:** 2026-12-30 by hermes-deepseek-flash (cron seat f1)
- **Method:** run id resolved from this workflow's OWN runs endpoint (`actions/workflows/<id>/runs?branch=main`); log zip pulled with `gh api repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52323137856/logs`; every quoted line below asserted programmatically as a verbatim substring of the raw runtime log (source-echo lines rejected).

## Mechanism

Scheduled probe of the news live-stream catalogue: HTTP-checks each channel URL and prints an OK/WARN/FAIL line per channel; the step only fails on hard failures, and finishes with a summary.

## Cited runtime evidence (verbatim, timestamped)

```log
2026-12-28T15:12:41.5069116Z   [OK] CBC News uploads: Uploads from CBC News
2026-12-28T15:12:41.5073392Z   [WARN] Sky News live stream: HTTP 404
2026-12-28T15:12:41.5076790Z   [WARN] India Today live stream: HTTP 404
2026-12-28T15:12:41.5078850Z   Results: 8 OK, 9 warnings, 0 failures
2026-12-28T15:12:41.5083299Z Health check complete.
```

## Caveat

9 of 17 channels returned HTTP 404 (`Sky News`, `Al Jazeera`, `France 24`, `DW`, `NHK`, `Euronews`, `TRT`, `WION`, `India Today`) yet the run is green because they are classified as warnings - the catalogue keeps serving dead URLs and nothing downstream is alerted.

## What the next run must show

Either the 404 channels re-pointed to working URLs, or an explicit decision recorded that 404 is tolerated; the summary line should read 17 OK, 0 warnings.
