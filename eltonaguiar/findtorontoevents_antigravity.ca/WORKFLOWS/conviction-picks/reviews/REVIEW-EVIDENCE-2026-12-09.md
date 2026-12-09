# conviction-picks - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence MEDIUM** - run concluded success but the log contains http_401_403 x17, rate_limited x2 - markers only; confirm the step depends on the failing call

## Run under review

- run id: `48170122469`  conclusion: `success`  duration: `98.0s`  branch: `866f1125b04f`
- workflow file: `.github/workflows/conviction-picks.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| http_401_403 | 17 |
| rate_limited | 2 |
| error_line | 34 |

### http_401_403
    2026-12-07T17:53:22.2793142Z   [WARN] Bybit batch fetch failed: HTTP Error 403: Forbidden
    2026-12-07T18:52:51.9163027Z   [WARN] Bybit batch fetch failed: HTTP Error 403: Forbidden

### rate_limited
    2026-12-08T21:54:12.8258659Z     ❌ Alpha Engine: 25.2% WR (429 trades)
    2026-12-08T21:54:12.8258652Z     ❌ Alpha Engine: 25.2% WR (429 trades)

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 24 (6812 lines) from `runs/conviction-picks/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
