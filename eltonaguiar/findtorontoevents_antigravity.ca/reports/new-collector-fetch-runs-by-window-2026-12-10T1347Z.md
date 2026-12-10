# New collector: fetch runs by time window, and separate "never started" from "failed"

**Added 2026-12-10T13:47Z** (`tools/fetch_run_window.py`), written after the 355-workflow burst discovery.

## The problem it solves

The corpus collector walks *workflow → latest runs*. That shape is blind to an event that touches hundreds of workflows at
once, and expensive to find that way: the 2026-12-09T10:44–10:48Z burst (355 distinct workflows failing) costs ~355
per-workflow queries, and **zero** if the walk happens before the burst — which is exactly what happened.

One `created=<range>` query returns every workflow's runs together. The same burst was characterised completely in **6
paginated calls**.

## The second job: `RUN_NOT_STARTED`

A run whose `run_started_at` equals `created_at` and whose conclusion is `failure` **created no job**. GitHub still records
`failure`. That is evidence about the service, not about the workflow, and it must never move a verdict to RED. The
classifier separates:

| condition | class |
|---|---|
| conclusion `failure`, `run_started_at == created_at` | **`RUN_NOT_STARTED`** |
| conclusion `failure`, started later | `FAILED` |
| otherwise | conclusion as-is |

Usage:

```
python tools/fetch_run_window.py --created 2026-12-09T10:40:00Z..2026-12-09T11:00:00Z \
    --out _state/run-windows/2026-12-09T1040.json
```

## The self-test earned its keep immediately

The first run of `--self-test` **failed**, on my own summariser:

```
AssertionError: {'runs': 2, 'failure': 0, ..., 'other': 1}   # expected failure == 1
```

`classify()` returns `"FAILED"`, but the counter tested `k in ("RUN_NOT_STARTED", "failure")` — so every real failure fell
through to `other`. Without the negative test this tool would have reported "0 failures" on every window and looked fine.

Now passing:

```
self-test: zero-job run classified RUN_NOT_STARTED, real failure kept FAILED, pagination stops on a short page -- OK
```

Covered by the test: the zero-job classifier both ways, a success being neither, a pending run, pagination stopping on a
short page (2 calls for 103 runs at page=100), and the per-workflow bucketing.

## Status — written, self-tested, NOT yet run against the API

Both budgets were dry when this was written (token core 0/5,000 until 13:48:07Z; the per-IP bucket 403ing). The first live
window run is the next cycle's job, and its output belongs in `_state/run-windows/` so the burst is recorded rather than
merely described.
