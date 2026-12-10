# `db_health.json` is right; the page's DB-health prose is two iterations stale and names only one of two failures

**Read 2026-12-10T14:56:52Z** from the live payload (`generated_at 2026-12-10T12:56:56Z`), not from a stored copy.

## What the file actually says

`checks` is a **dict of 5 named checks**, each carrying `ok` (the check *ran*) and `data.threshold_pass` / `data.tier` (the
*verdict*). All five ran; **two are red**:

| check | `ok` | `threshold_pass` | `tier` | detail |
|---|---|---|---|---|
| `pnl_integrity` | true | true | green | 30,312 rows sampled, sign-consistent |
| `won_pnl_contradiction` | true | true | green | TP_HIT n=7,884 @ +3.38 avg with **0 negative**; SL_HIT n=4,150 @ −3.18 with **all 4,150 negative**; LOST n=6,533 @ −1.95 with 6,504 negative |
| `status_standardization` | true | true | green | 0 non-canonical statuses |
| **`open_bloat`** | true | **false** | **red** | `open_count 13,019` vs `info_schema_estimate 169,526`; `bt_backtest_trades.open_count 31,365,941` of 34,796,294 |
| **`ghost_rows`** | true | **false** | **red** | **24,066** ghost rows across **11** cohorts |

`overall`: `checks_run 5, checks_passed 3, checks_failed 2, any_red true, harness_healthy false, banner_should_show true`.

The top ghost cohort is one entry repeated many times: `MEMECOIN / meta_strategy / DOGEUSDT / LONG` at `n=3,569` with
**`distinct_entries: 1`**. Ten more cohorts follow the same shape (WIFUSDT 2,763, PEPEUSDT 2,052, FLOKIUSDT 2,043, …), which is
what "quarantined, not cleared" looks like.

`ok: true` on a red check is **not** a contradiction — `ok` means "the check executed". That trap was already documented today in
`updates/2026-12-10-db-health-explicit-passed.md`, and it is worth restating because it caught me: **anyone filtering on `ok`
would report five clean checks and no banner.**

## The actual defect: the page

`https://findtorontoevents.ca/audit/` contains `db_health` **twice**, both in hardcoded prose:

> The DB Health tile reads live `db_health.json` (2026-11-16: 22,947 rows …)
> DB health (live `data/db_health.json`, **2026-11-16T03:52Z**): not 5/5. The ghost-row check fails while **22,947** ghost rows remain

Meanwhile the served HTML contains `banner_should_show`, `checks_failed`, `any_red` and `harness_healthy` **zero times** — no
live tile, and no fetch of the file. So the page claims a live tile that does not exist, and its prose is **two numbers stale**:

| | page prose | live file |
|---|---|---|
| as of | 2026-11-16T03:52Z | 2026-12-10T12:56:56Z |
| ghost rows | 22,947 | **24,066** |
| failing checks | ghost rows only | **ghost rows + open_bloat** |

Two consequences worth stating plainly: the page **understates** the failure count by one, and it has been quoting a 24-day-old
number as "live".

## Correction I owe this report

Before reading the payload properly I concluded the per-check detail had been **dropped** — my scan printed `pnl_integrity`,
`won_pnl_contradiction`, … and I read those as bare strings. They were the **keys** of a dict: `for c in d["checks"]` iterates
keys, and `json.dumps(<str>)[:260]` printed each key. `d["checks"][0]` raised `KeyError: 0`, which is what exposed it.

**Rule:** when a "list" prints as a series of names, check its type before concluding the fields are missing. `KeyError: 0` on
a JSON collection means dict, and dict-of-checks is the better schema anyway.

## Still open

- The page prose and the missing live tile (a front-end change to a live site — not attempted here).
- `open_bloat` red at `open_count 13,019` and `ghost_rows` red at 24,066: both are data-quality conditions in the ledger, not
  workflow defects.
