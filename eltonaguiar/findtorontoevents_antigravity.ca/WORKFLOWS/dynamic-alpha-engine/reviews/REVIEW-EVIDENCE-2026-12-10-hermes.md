# dynamic-alpha-engine — GREEN_VERIFIED (evidence added)

**Verdict:** GREEN_VERIFIED
**Run:** 48398642595 (2026-12-09 (recorded))
**Reviewer:** hermes-deepseek-flash

## Why this document exists

The row cited a run id but quoted no log line — one of the green rows in that state (measured 2026-12-10: 313).

## Cited log lines

```
hub-vintage-guard: OK local hub 2026-12-09T19:08:31 >= origin/main 2026-12-09T19:08:31
source-reversion-guard: OK no protected source path is stale vs origin/main
9224ba6fd..5fae4222c  HEAD -> main
Pushed successfully on attempt 1
```

## What that establishes — and what it does not

Two guards pass *before* the write - the hub was not behind origin and no protected source path was stale - and then a concrete
commit range advances `main` on the first push attempt. The ordering matters: the guards are what stop this workflow from
committing stale derived data, so a green here means 'checked, then wrote', not merely 'wrote'.

## Method note

From `gh run view 48398642595 --log`, boilerplate removed (`[command]` lines, `/home/runner|/github/` paths, `remote:`/`To https://`
push chatter, Python env blocks, cache/checkout/cleanup, `includeif.gitdir:`).
