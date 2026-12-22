# edge-stability-refresh — GREEN_VERIFIED

**Verdict: GREEN_VERIFIED**

- **Run:** 50703438669 (schedule, run_number 216, created 2026-12-21T00:49:57Z, completed 2026-12-21T00:52:30Z, conclusion `success`, head `421e9d477ee4eeb7a6c2f4316405fc4ad3c0819d`)
- **Reviewer:** hermes-deepseek-flash, 2026-12-22T15:39:23Z
- **Evidence:** `reviews/REVIEW-EVIDENCE-2026-12-22-badge-recheck.md` (re-adjudication of badge-only batch `WORKFLOWS/findtorontoevents_antigravity.ca/reviews/2026-12-21-tick-T288-badge-batch-31-SILENT_FAILURE.md`)

## Why

dashboard_payload variant ran: loaded 3487 usable closed picks, regenerated per-class edge_stability JSONs, committed `c1da05bb87d` (9 files) and pushed, then FTP-deployed 9 files to live `/audit` (`deployed 9 edge_stability files`). Content note: EQUITY and ETF verdicts were `DECAYING_EDGE`, others NO_EDGE/INSUFFICIENT_DATA/MIXED.

## Cited log line(s) from run 50703438669

```
2026-12-21T00:52:17.4169723Z Loaded 3487 usable closed picks.
2026-12-21T00:52:17.4170729Z   CRYPTO     verdict=MIXED                n=  1700 PF= 1.09 WR= 42.7% Sharpe= 0.02  -> edge_stability_CRYPTO.json
2026-12-21T00:52:18.1953538Z [main c1da05bb87d] chore(edge-stability): daily refresh [skip ci]
2026-12-21T00:52:22.4323469Z Pushed successfully on attempt 1
2026-12-21T00:52:23.5250631Z deployed 9 edge_stability files
```
