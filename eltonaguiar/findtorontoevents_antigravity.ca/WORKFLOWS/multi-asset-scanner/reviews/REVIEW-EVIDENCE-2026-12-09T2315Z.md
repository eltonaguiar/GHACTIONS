# multi-asset-scanner — GREEN_VERIFIED

**Run:** 48401610974 (2026-12-09T20:47:04Z, `schedule`, `main`, conclusion: success)

## Cited log

```
hub-vintage-guard: OK local hub 2026-12-09T19:08:31.670357+00:00 >= origin/main 2026-12-09T19:08:31.670357+00:00
source-reversion-guard: OK no protected source path is stale vs origin/main
a6b340316..c00f473cd  HEAD -> main
Pushed successfully on attempt 1
```

A scanner that commits its output: the commit range is in the log, the push landed first try, and both guards
confirm the artefact is not older than `origin/main` and that no protected path was reverted to get there.

## What this evidence does not cover

Whether the scanned universe was non-empty, and whether anything downstream reads what was written. The push proves
the producer works; the `output_chain` question (who reads it) is separate and is only answered for the non-green rows.

## What the next run must show

`HEAD -> main` plus both guards. If a future run pushes an empty diff, `Pushed successfully` would still appear —
the diff size, not the push, is the number to check.
