# monthly-calibrator-refit — GREEN_VERIFIED (evidence added)

**Verdict:** GREEN_VERIFIED
**Run:** 48268953966 (2026-12-09 (recorded))
**Reviewer:** hermes-deepseek-flash

## Why this document exists

The row cited a run id but quoted no log line — one of the green rows in that state (measured 2026-12-10).

## Cited log lines

```
[main 31dfb8b2] chore(M-060): monthly confidence calibrator refit 2026-12 [skip ci]
2 files changed, 541 insertions(+), 540 deletions(-)
35c0e9c6..31dfb8b2  HEAD -> main
Pushed successfully on attempt 1
Failed to save: Unable to reserve cache with key setup-python-Linux-x64-... 
```

## What that establishes — and what it does not

The commit and its diff size are the evidence: `2 files changed, 541 insertions(+), 540 deletions(-)` is a calibration table
rewritten in place plus one other file, pushed on the first attempt. The trailing `Failed to save: Unable to reserve cache` is a
**runner cache collision, not a defect** - it happens after the work landed, and the run is correctly green. It is quoted here
so a future reviewer does not rediscover it and mistake it for a masked failure.

## Method note

From `gh run view 48268953966 --log`, boilerplate removed (`[command]`, `/home/runner|/github/` paths, `remote:`/`To https://`,
Python env blocks, cache/checkout/cleanup, `includeif.gitdir:`).
