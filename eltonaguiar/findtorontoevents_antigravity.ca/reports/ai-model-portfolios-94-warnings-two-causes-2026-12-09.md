# The loudest green workflow in the estate: 94 warnings and two structural causes — 2026-12-09 (wakeup 109)

`ai-model-portfolios-daily` is the top annotation emitter of the 618 archives collected this session — **94
`##[warning]` lines on a green run**, and zero `##[error]`. That makes it a *starving* workflow rather than a
crashing one: it never fails, it silently works with missing data.

**Landed `1374a925f9`** in `tools/portfolios/prices.py`.

## Cause 1 — a 23-symbol coingecko table
`_coingecko_id()` was a hardcoded dict of the majors. Anything outside it raised
`ValueError("no coingecko id for X")`, so that source was **dead for the whole run for every non-major**. From this
run alone: `IMXUSDT`, `DYDXUSDT`, `SANDUSDT`, `INJUSDT`, `HBARUSDT`, `FTMUSDT` — each repeated three times by the
failover loop.

Now: known symbols still take the table path with **no network call**; unknown symbols resolve once through
`/search` and cache per process, and an unresolvable id caches as `None` so a bad symbol costs one lookup rather
than one per call.

## Cause 2 — a dotted ticker blind spot
`_stooq_history()` appended `.us` only when the symbol had **no dot**, so `BRK.B` tried bare `brk.b` (404) and never
tried the form stooq actually serves, `brk-b.us`. It then fell through to AlphaVantage, which raises
`ALPHAVANTAGE_API_KEY not set` — **two of the three equity sources dead for one spelling of one ticker.** The
candidates are now `['brk.b', 'brk-b.us']`.

## Verified before shipping
HTTP layer stubbed: known symbol → table, 0 calls · unknown → 1 call then cached · repeat → 0 calls ·
unresolvable → `None` cached, no repeat · BRK.B candidates → `['brk.b', 'brk-b.us']`.
`tests/test_portfolios_prices_atexit.py` **1 passed** · `tests/test_crypto_data_failover.py` **63 passed**.

## Validation owed
The next `ai-model-portfolios-daily` run must show fewer `no coingecko id` and stooq-BRK.B lines **and** more symbols
resolving a price history. Until then this is `PENDING_VALIDATION`.

## Why this workflow was invisible to every prior sweep
It is **not schedule-triggered**, so a `event:schedule` enumeration cannot see it. It only surfaced because the
browser pass collected archives for *every* workflow, not just the scheduled ones.

## Rule this adds
*78 warnings on a green run is not a healthy workflow, it is an unmeasured one.* Warning volume per run belongs next
to failure rate on the inventory page — a workflow that quietly loses half its inputs scores perfectly on every
conclusion-based metric.
