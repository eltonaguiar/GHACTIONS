# Badge-evidence review — kalshi-snapshot

- **Verdict:** GREEN_VERIFIED (was GREEN_VERIFIED)
- **Run:** 52420059272 (schedule, main) — conclusion success
- **Reviewed:** 2026-12-28 by hermes-deepseek-flash (badge-only backlog batch)
- **Method:** run id resolved from this workflow's OWN runs endpoint; full run log downloaded and read; script text echoed into the log is rejected as evidence, only timestamped runtime output is quoted.

## Verbatim runtime evidence

```
2026-12-29T00:50:41.0581436Z  ! [rejected]            HEAD -> main (fetch first)
2026-12-29T00:51:12.5245264Z Pushed successfully on attempt 3
```

## Cause / finding

Two ref-lock/fetch-first races then a successful push. The terminal line is the verdict, not the retry message.

## What the next run must show

the next run should push; persistent multi-attempt races point at fleet contention on main.
