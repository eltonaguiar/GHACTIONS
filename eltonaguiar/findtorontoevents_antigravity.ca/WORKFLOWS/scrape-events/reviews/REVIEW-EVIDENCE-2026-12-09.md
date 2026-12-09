# scrape-events - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence MEDIUM** - run concluded success but the log contains http_401_403 x21, http_404_410 x9 - markers only; confirm the step depends on the failing call

## Run under review

- run id: `47991289500`  conclusion: `success`  duration: `304.0s`  branch: `95fbf8113ef1`
- workflow file: `.github/workflows/scrape-events.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| http_401_403 | 21 |
| http_404_410 | 9 |
| error_line | 13 |

### http_401_403
    2026-12-08T05:05:09.9157543Z [BlogTO] Error fetching https://www.blogto.com/events/: 403 Client Error: Forbidden for url: https://www.blogto.com/events/
    2026-12-08T05:05:09.9159604Z [BlogTO] Error fetching https://www.blogto.com/events/?date=today: 403 Client Error: Forbidden for url: https://www.blogto.com/events/?date=today

### http_404_410
    2026-12-08T05:07:25.7358804Z [Toronto Events Weekly] Error fetching https://torontoeventsweekly.ca/events: 404 Client Error: Not Found for url: https://torontoeventsweekly.ca/events
    2026-12-08T05:07:25.7359672Z [Toronto Events Weekly] Error fetching https://torontoeventsweekly.ca/weekly: 404 Client Error: Not Found for url: https://torontoeventsweekly.ca/weekly

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 10 (2943 lines) from `runs/scrape-events/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
