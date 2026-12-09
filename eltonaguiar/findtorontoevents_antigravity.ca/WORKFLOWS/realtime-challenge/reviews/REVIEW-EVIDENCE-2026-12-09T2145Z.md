# realtime-challenge — GREEN_VERIFIED

**Run:** 48396336963 (2026-12-09T20:19Z, `schedule`, `main`, conclusion: success)

## Cited log

```
hub-vintage-guard: OK local hub 2026-12-09T19:08:31.670357+00:00 >= origin/main 2026-12-09T19:08:31.670357+00:00
source-reversion-guard: OK no protected source path is stale vs origin/main
12d4816b7..656dd3281  HEAD -> main
Pushed successfully on attempt 2
```

## Why this is a strong green

Three independent things had to be true: the hub artefact is not older than `origin/main`, no protected source
path was reverted, and the resulting commit actually landed. The log shows all three, including the commit
range (`12d4816b7..656dd3281`), so the side effect is verifiable from the log rather than inferred from a badge.

## Caveat

`Pushed successfully on attempt 2` — the first push lost a race to another writer. That is expected on a repo
committing every few minutes, but it means the guard sequence ran twice; a failure in the first attempt would be
invisible unless the retry loop logs it (it did not print attempt 1's error here).

## What the next run must show

Both guards `OK` and `HEAD -> main` on some attempt, with the attempt number stated. If retries become frequent,
log the reason for each failed attempt.
