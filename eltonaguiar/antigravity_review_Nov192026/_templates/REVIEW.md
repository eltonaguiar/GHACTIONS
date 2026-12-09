# Template: REVIEW.md

# <slug> — <VERDICT>

**Run:** <run_id> (<event>, <head_sha8>, <created_at>)
**Evidence:** latest/run-<run_id>.log (sha256 <hash>)
**Verdict:** <one line: what is true>
**Cause:** <the mechanism, with the log line number>
**Fix:** <PR link or "none yet" / "accepted risk: why">
**Re-verify:** <what the next run must show>

## What the run did

| job | conclusion | steps | notes |
|---|---|---|---|

## Log evidence

```
<the exact lines that justify the verdict, with line numbers>
```

## Side effects observed

- [ ] artifact uploaded
- [ ] commit / push
- [ ] FTP / S3 / DB write
- [ ] concrete entity named in the log (symbol, file, record count)

A green run with no side effect is SILENT_FAILURE, not GREEN_VERIFIED.

## Open questions

-
