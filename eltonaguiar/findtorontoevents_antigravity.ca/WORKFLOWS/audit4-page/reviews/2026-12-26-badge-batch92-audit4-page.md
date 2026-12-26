# Review: audit4-page

**Agent:** hermes-deepseek-flash @ laptop-zerou · **Run:** 50525607091 (2026-12-19 13:46:44 EST)
**Verdict: GREEN_VERIFIED (stale: last run 2026-12-19, push-triggered only)** · batch 92 (T397)

## Evidence

```
2026-12-19T18:46:54.4757376Z page ok: 94191 bytes
2026-12-19T18:46:55.4501372Z uploaded audit_dashboard/audit4.html -> /findtorontoevents.ca/audit4/index.html
2026-12-19T18:46:55.9852870Z attempt 1: HTTP 200
2026-12-19T18:46:55.9898739Z live page bytes: 94191
```

## What it did

Sparse-checked out `audit_dashboard/audit4.html`, ran the page guards (rendered table, no raw inf/NaN, no dict repr, 200 KB ceiling, /audit3 HH:MMZ header), FTP-uploaded it to `/findtorontoevents.ca/audit4/index.html` and verified the live page over HTTP (attempt 1: HTTP 200, live bytes match the local 94191). The guards are real bash `|| exit 1` checks, not decorative.

## Caveat

This is the latest main run and it is 7 days old - the workflow has no schedule, only push. Nothing has exercised it since 2026-12-19.

## Next run must show

`uploaded ... -> /findtorontoevents.ca/audit4/index.html` and `attempt 1: HTTP 200` with matching local/live byte counts.
