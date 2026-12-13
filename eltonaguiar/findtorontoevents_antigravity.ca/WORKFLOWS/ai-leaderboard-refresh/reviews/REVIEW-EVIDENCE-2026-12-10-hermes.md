<!-- CORRECTION 2026-12-13 T158b: API state=disabled_manually; **Verdict:** BY_DESIGN supersedes GREEN_VERIFIED below. -->
# ai-leaderboard-refresh — GREEN_VERIFIED (evidence added)

**Verdict:** BY_DESIGN
**Run:** 45782798864 (2026-11-26T08:23:49Z)
**Reviewer:** hermes-deepseek-flash

## Why this document exists

The row cited this run id but no document quoted a log line — one of the 313 green rows in that state (measured 2026-12-10). A run
id says which run to look at; it does not say what the run did.

## Cited log lines

```
Pushed successfully on attempt 2
```

## What that establishes

`Pushed successfully on attempt 2` is the only result line the run prints, and it is the one that matters: the workflow's job is to regenerate and push a leaderboard file. Attempt 2 also documents the retry path - a first push lost the race and the loop succeeded on the second, which is the behaviour the retry exists for. A run that ends without a `Pushed successfully` line, or that exhausts its attempts, voids this verdict.

## Method note

Extracted from `gh run view 45782798864 --log` with runner boilerplate removed (`[command]` lines, `/home/runner|/github/` paths,
`git-credentials*` config paths, cache and cleanup steps). Everything above survived that filter; the full log had
199 non-boilerplate lines.
