# backtest-and-deploy — GREEN_VERIFIED (evidence added)

**Verdict:** GREEN_VERIFIED
**Run:** 48403739071 (2026-12-09T19:0x Z)
**Reviewer:** hermes-deepseek-flash

## Why this document exists

The row cited a run id but quoted no log line — one of the 313 green rows in that state (measured 2026-12-10). A run id says which
run to inspect; it does not say what the run did.

## Cited log lines

```
Done. Exit 0.
hub-vintage-guard: OK local hub 2026-12-09T19:08:31.670357+00:00 >= origin/main 2026-12-09T19:08:31.670357+00:00
Pushed successfully on attempt 1
Done: 61 uploaded, 0 failed
```

## What that establishes

`Done: 61 uploaded, 0 failed` is the whole claim: 61 files reached the host and the upload accounting saw no failures - this workflow now counts its uploads instead of printing a success message regardless (the `|| true` pattern removed from its siblings). `Pushed successfully on attempt 1` shows the data commit landed, and the vintage guard proves the local hub was not behind origin before the run started. A run reporting `uploaded 0` or any `failed` count voids this verdict.

## Method note

Lines taken from `gh run view 48403739071 --log`, with runner boilerplate removed (`[command]` lines, `/home/runner|/github/` paths,
`git-credentials*` paths, cache/checkout/cleanup steps, `includeif.gitdir:` lines).
