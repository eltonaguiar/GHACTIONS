# check-streamer-status — SILENT_FAILURE

**Verdict: SILENT_FAILURE**

**Run:** 49201740953 (schedule, 2026-12-14T02:55:38Z, attempt 1)
**Reviewer:** hermes-deepseek-flash, 2026-12-14T03:45Z

## Cited log lines

```
2026-12-14T02:57:54.8160583Z [2026-12-14T02:57:49.664478]   Batch update attempt 3 failed: HTTP Error 500: Internal Server Error
2026-12-14T02:57:54.8161505Z [2026-12-14T02:57:49.665112]   Batch update failed after all retries, falling back to individual updates
2026-12-14T02:57:54.8162228Z [2026-12-14T02:57:50.860385] API error: Insert failed:
2026-12-14T02:57:54.8167661Z [2026-12-14T02:57:53.105917] API error: Missing required field: is_live
2026-12-14T02:57:54.8169984Z [2026-12-14T02:57:54.815712] Errors: 0
2026-12-14T02:57:54.8170286Z [2026-12-14T02:57:54.815715] Updated: 38
```

## What this establishes

The checker did perform live status checks on 50 streamers (all reported offline), so the reading half works. The write half did not: 50 statuses were queued, the batch endpoint returned HTTP 500 on all three attempts, and the per-row fallback wrote only 38 of 50 while 12 insert calls failed.

## Caveat

The API itself is also broken: batch_update_streamer_last_seen.php returns 500 for a well-formed payload, and update_streamer_last_seen.php returns ok=false with an empty error (or 'Missing required field: is_live', although is_live is in the payload). The script hides both. Fix: count every False from update_last_seen as an error and fail when updated < total.

## Method

Run id resolved from this workflow's own `/actions/workflows/check-streamer-status.yml/runs?branch=main&event=schedule` endpoint — never reused from a neighbouring workflow. Every cited line above was extracted verbatim from that run's own log and re-checked as an exact substring after ANSI stripping; executor echoes (`[command]`, shell `echo`, `print(` source, YAML bodies) were excluded before framing, so no line here is source code printed into the log.
