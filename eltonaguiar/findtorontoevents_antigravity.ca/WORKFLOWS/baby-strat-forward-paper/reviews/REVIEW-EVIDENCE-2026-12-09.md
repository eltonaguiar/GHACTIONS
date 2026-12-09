# baby-strat-forward-paper - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence HIGH** - run concluded success but the log contains module_not_found x5, http_401_403 x19, rate_limited x36, timeout x1

## Run under review

- run id: `48168663572`  conclusion: `success`  duration: `1394.0s`  branch: `fa41a9590ce2`
- workflow file: `.github/workflows/baby-strat-forward-paper.yml`  triggers: `push, schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| module_not_found | 5 |
| http_401_403 | 19 |
| rate_limited | 36 |
| timeout | 1 |
| error_line | 200 |

### module_not_found
    2026-12-07T17:41:07.2275932Z   [WARN] Early hatch check skipped: No module named 'incubator'
    2026-12-07T18:48:06.8348102Z   [WARN] Early hatch check skipped: No module named 'incubator'

### http_401_403
    2026-12-07T17:30:46.0592967Z   bybit failed: bybit GET https://api.bybit.com/v5/market/instruments-info?category=spot 403 Forbidden {
    2026-12-07T18:34:17.8674652Z   bybit failed: bybit GET https://api.bybit.com/v5/market/instruments-info?category=spot 403 Forbidden {

### rate_limited
    2026-12-07T17:41:23.4462141Z Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    2026-12-07T17:41:23.4462823Z 2026-12-07 17:41:23,446 [WARNING] huggingface_hub.utils._http: Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate

### timeout
    2026-12-08T19:54:55.8856330Z Rebase failed or timed out, aborting rebase and trying merge strategy...

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 25 (17769 lines) from `runs/baby-strat-forward-paper/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
