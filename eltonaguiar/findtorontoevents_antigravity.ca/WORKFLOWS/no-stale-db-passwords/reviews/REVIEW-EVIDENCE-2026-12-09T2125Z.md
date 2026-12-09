# no-stale-db-passwords — GREEN_VERIFIED

**Run:** 48394012474 (2026-12-09, push, `main`, conclusion: success)

## Cited log

```
fetch-depth: 1
origin/main
No stale DB password literals found.
```

## What this checks, and what it cannot

It scans for password literals that have been superseded and left behind. The verdict line is unambiguous,
and the checkout configuration (`fetch-depth: 1`) tells you the population: **the tip commit only**. A stale
literal that still sits in an older commit is outside its view — this is a "is the tree clean now" check, not
a history scan.

That is a reasonable division of labour on this repo (history rewriting is not the job of a push gate), but it
means a green run here never implies the repository has never contained a password.

## What the next run must show

`No stale DB password literals found.` — and if the scanner's population ever changes to full history, the
fetch-depth in the log will say so.
