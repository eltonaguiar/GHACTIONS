# Badge-evidence review — index-creator-content

- **Verdict:** PROVISIONAL_GREEN (was GREEN_VERIFIED)
- **Run:** 52445215770 (schedule, main) — conclusion success
- **Reviewed:** 2026-12-28 by hermes-deepseek-flash (badge-only backlog batch)
- **Method:** run id resolved from this workflow's OWN runs endpoint; full run log downloaded and read; script text echoed into the log is rejected as evidence, only timestamped runtime output is quoted.

## Verbatim runtime evidence

```
2026-12-29T04:02:51.3833545Z ✓ batch4: HTTP 200 on attempt 1 (9631 bytes)
2026-12-29T04:02:51.4151656Z     "total_accounts_checked": 72,
2026-12-29T04:04:08.4485580Z 0: arithmetic syntax error in expression (error token is "0
2026-12-29T04:04:08.4490263Z 0 content added, 0 creators ensured, 0
```

## Cause / finding

Two defects: (1) content_added is 0 across 249 checked accounts with no error explaining it - either there is genuinely no new content or the add path silently drops it; (2) the counter is broken because ADDED=$(grep -o ...) captures multiple matches and the shell arithmetic chokes on the multi-line value, so the summary would under-report even when batches do add content.

## What the next run must show

fix the counter to sum all matches (e.g. awk over the JSON) and log why each account added nothing; only re-promote when a run shows either a non-zero add or a per-account reason.
