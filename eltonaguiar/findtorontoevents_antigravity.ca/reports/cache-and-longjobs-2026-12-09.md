# Long-running jobs: cache state and where the minutes actually go - 2026-12-09

Measured against the live API and the workflow files, after the 12-workflow long-run table was produced.

## The cache was full, and two workflows could never hit it

`GET /repos/.../actions/caches` reported **10.00 GB of a 10 GB ceiling across 63 entries**. A full cache is worse
than a cold one: every miss evicts something a different workflow needed, so installs repeat and the queue gets
slower. Three findings:

1. **39 PR-scoped copies held 2.06 GB.** Caches are branch-scoped, so each PR run re-saved the same pip
   environment under `refs/pull/<n>/merge` - `Linux-pip-ci-3.11-…` existed twice at 1.3 GB (main + PR 1717).
   **Deleted: 2.06 GB freed, cache now 7.94 GB.**
2. **`baby-strat-forward-paper` had no pip cache at all.** Its `setup-python` step had no `cache: pip`, so
   `pip install torch --index-url …/whl/cpu` (~200 MB) plus pandas/ccxt/chronos re-downloaded on all 199 runs.
   **Fixed:** `actions/cache` over `~/.cache/pip`.
3. **`alpha-engine-live` keyed its PEAD cache on `${{ github.run_id }}`.** Unique per run means write-always,
   never restore; four `pead-*` entries were sitting in the cache. Its own comment claimed 7-day rotation.
   **Fixed:** ISO-week bucket - one write per week, hits in between.

Both fixes merged in #1753.

## Correcting the cost signals

| signal said | measurement |
|---|---|
| `audit-dashboard` install: 139 | **14** `pip install` commands (10 redundant `pymysql 2>/dev/null || true`); its pip cache *is* enabled with `cache-dependency-path: requirements.txt` |
| installs dominate the long jobs | they don't - the cache was full, which is a different fault with a different fix |
| `audit-dashboard` timeout: 532 | network waits inside **5-minute step caps**, not compute |

So `audit-dashboard`'s 110 min/job and 27% failure are not dependency time. Six of its steps carry
`timeout-minutes` and the timeout hits are HTTP waits being cut short. **Sharding it by asset class** is the real
fix - it is a 2,117-line workflow with 3 jobs - and that is a structural change, not a cache change.

## Where the remaining cache budget sits

| family | size | entries | note |
|---|---|---|
| setup-python pip | 3.70 GB | 15 | one per Python patch version (3.10/3.11/3.12) |
| Linux-pip-ci (ci-tests) | 3.51 GB | 4 | matrix 3.11 + 3.12, keyed on requirements |
| Linux-pip (workflow-level) | 2.09 GB | 2 | second scheme for the same dependency set |
| site-mirror | 0.50 GB | 1 | |
| gitleaks | 0.19 GB | 36→0 | one 5.7 MB copy per PR ref; deleted with the PR sweep |

Three pip schemes for one dependency set is the next consolidation: pick one (`actions/cache` keyed on a single
lock file, `restore-keys` fallback) and stop `setup-python`'s builtin cache from creating a variant per Python
patch version. Worth ~2-3 GB and turns a miss back into a hit.

## Downloads: `baby-strat-forward-paper`

2,451 download signals in the retained window - it fetches per symbol. Batching (one OHLCV request for a symbol
list, or `ccxt.fetch_ohlcv` across a shared timeframe) cuts both time and the 404 noise. Not changed here because
it alters data shape and needs the consumer checked.

## Discord: disabled by one switch, data untouched

See #1754. 88 `DISCORD_*` env lines across 43 active workflows now read
`${{ vars.DISCORD_ENABLED == 'true' && secrets.X || '' }}`. With the repo variable absent, every sender sees an
empty webhook and returns; every scanner keeps running. The earlier idea of adding `if:` gates to Discord *steps*
was reverted after review: the Discord env vars sit in data steps too (`Run Coinglass DNA Scanner`,
`Aggregate signals`), so step-level gating would have stopped trading work.

