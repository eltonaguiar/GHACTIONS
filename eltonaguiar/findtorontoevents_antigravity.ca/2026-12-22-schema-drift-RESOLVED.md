# schema-drift-audit: four stacked defects, resolved. Baseline is now real (477 tables).

The workflow had been red every night since 2026-12-14. It was not one bug. It was four, each
hiding the next, and none visible from an exit code.

## The four, peeled one dispatch at a time

| # | dispatch | error line | defect | fix |
|---|---|---|---|---|
| 1 | 50932903471 | `Can't connect to MySQL server on 'localhost' ([Errno 111] Connection refused)` | `secrets.DB_HOST` does not exist → `DB_HOST` empty → tool defaults to `localhost` | #2552 `b7e14c8c` |
| 2 | 50933206779 | `(1045, "Access denied for user 'runner'@'3.42.157.91'")` | host now correct; `DB_USER` empty → pymysql used the OS user | #2553 `82a5505d` |
| 3 | 50933698277 | `! [rejected] main -> main (fetch first)` ×3 | credentials now correct, **477 tables read, 42,114 lines committed**; retry loop retried `git push` alone against a moving `main` | #2554 `c7bc0a1a` |
| 4 | 50934457760 | — | **SUCCESS** | baseline written |

## What each dispatch proved

Dispatch 1 proved the job could not reach a server at all. Dispatch 2 proved the host fix
worked (the error changed from "refused" to "access denied", naming the real host). Dispatch 3
proved the snapshot itself works — the log printed `973997 tools/data/schema_baseline.json`,
`tables: 477`, then failed only on the push. Dispatch 4 completed the chain.

That ordering matters: had I "fixed" the baseline by hand-editing JSON, I would have masked
three defects and the nightly check would have compared against a fiction.

## Final state

`tools/data/schema_baseline.json` on `main`:

```
size:         973,997 bytes   (was 136)
generated_at: 2026-12-22T00:24:08.231388+00:00
tables:       477
sample:       ENHANCEMENT_BONDS, ENHANCEMENT_COMMODITIES, ENHANCEMENT_CRYPTO, ENHANCEMENT_ETFS
```

So the nightly `--check` (cron `40 3 * * *`) now has something to compare for the first time
since 2026-12-14, and if the schema moves it will say *which* table or column, instead of
`Baseline is empty — nothing was compared`.

## What I got wrong on the way

I recorded this workflow's cause twice from exit codes and was wrong both times:

1. "guard fired: real schema drift was found" — false. Nothing was compared.
2. "empty baseline, needs generating" — true but incomplete; the baseline could not be generated
   because the job could not authenticate.

The actual first error line was `Can't connect to MySQL server on 'localhost'`. Reading the log
body, not the conclusion, is what produced the third and correct answer. The lesson generalises:
a workflow whose job exits 1 tells you *that* it failed, and the log tells you *which* of your
assumptions was false.

## Why the push loop mattered

`main` here is written by scheduled workflows every few minutes. A retry that repeats
`git push` cannot succeed once the remote has moved — it must fetch and rebase. The first
version reported the commit step as `success` while nothing landed, which is the silent-success
shape that let this sit red. The fix fails loudly (`::error title=baseline commit not pushed::`)
if all five attempts are rejected, so a green run now means the baseline is actually on main.

## Residual

If `DB_PASS_STOCKS` is ever rotated or revoked, dispatch 1's error returns (`1045`). That is the
correct signal and the failure text names it.
