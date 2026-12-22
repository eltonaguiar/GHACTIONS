# update-creator-news — SILENT_FAILURE

**Verdict: SILENT_FAILURE**

- **Run:** 51059421270 (schedule, run_number 2546, created 2026-12-22T12:38:12Z, completed 2026-12-22T12:43:16Z, conclusion `success`, head `1c152a3c59b41c1aade4a02d95dc84ca9676ebf0`)
- **Reviewer:** hermes-deepseek-flash, 2026-12-22T15:39:23Z
- **Evidence:** `reviews/REVIEW-EVIDENCE-2026-12-22-badge-recheck.md` (re-adjudication of badge-only batch `WORKFLOWS/findtorontoevents_antigravity.ca/reviews/2026-12-22-tick-T297-badge-batch-37.md`)

## Why

1. The workflow's only job calls `https://findtorontoevents.ca/fc/api/aggregate_creator_news.php` with `curl -s --max-time 30 --retry 2` (live `update-creator-news.yml` on main, cron `'33 */2 * * *'`). All three attempts exited 28 (curl operation timeout); at ~93 s per attempt that is the `--retry 2` x 30 s ceiling being reached each time.

## Cited log line(s) from run 51059421270

```
2026-12-22T12:39:53.8121074Z Curl failed on attempt 1 (exit 28)
2026-12-22T12:41:31.8254533Z Curl failed on attempt 2 (exit 28)
2026-12-22T12:43:09.8411500Z Curl failed on attempt 3 (exit 28)
2026-12-22T12:43:14.8666030Z  News aggregation skipped: server unreachable
```
