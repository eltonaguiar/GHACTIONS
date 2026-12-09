# smart-money-tracker - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence MEDIUM** - run concluded success but the log contains http_404_410 x20, rate_limited x1 - markers only; confirm the step depends on the failing call

## Run under review

- run id: `48168597774`  conclusion: `success`  duration: `456.0s`  branch: `7d0c9e3bf444`
- workflow file: `.github/workflows/smart-money-tracker.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| http_404_410 | 20 |
| rate_limited | 1 |
| error_line | 26 |

### http_404_410
    2026-12-08T21:50:10.3027364Z 2026-12-08 21:50:10 [utils] WARNING: Request failed (attempt 1/1): 404 Client Error: Not Found for url: https://www.sec.gov/Archives/edgar/data/1067983/000119312526463399/
    2026-12-08T21:50:11.9640699Z 2026-12-08 21:50:11 [utils] WARNING: Request failed (attempt 1/1): 404 Client Error: Not Found for url: https://www.sec.gov/Archives/edgar/data/1067983/000119312526463399/

### rate_limited
    2026-12-08T21:50:27.5229214Z 2026-12-08 21:50:27 [sec_13f] INFO:   DE Shaw | AAPL  | NEW_POSITION   | shares:            0 ->  315,401,996 (+0.0%) | value: $66,429,968,398K

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 27 (3756 lines) from `runs/smart-money-tracker/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
