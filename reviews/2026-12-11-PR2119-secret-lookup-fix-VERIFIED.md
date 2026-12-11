# PR #2119 — five secret lookups named a secret that does not exist (merged + verified 2026-12-11)

`secrets.ALPHAVANTAGE_API_KEY` and `secrets.MASSIVE_API_KEY` are not in the repository secret store.
GitHub evaluates an unknown `secrets.X` to the **empty string** and reports nothing, so env vars of
those names were always blank and every consumer fell back silently. Same class as #2115, which fixed
the `ALPHA_VANTAGE_KEY` spelling of the same key; this is the second spelling #2115 did not touch.

## What it actually broke, stated narrowly

Not the data. `etf-bond-scanner` fetched 80/80 ETF symbols and 14/14 bond symbols in the **pre-fix**
run too, because `ohlcv_failover` reaches yfinance first for those assets. What broke is the
**depth of the fallback chain**: `alpha_engine/ohlcv_failover.fetch_ohlcv_failover()` walks
Tiingo → Polygon → AlphaVantage, `_polygon_key()` reads `MASSIVE_API_KEY` *or* `POLYGON_API_KEY`,
and neither name was exported into that workflow's env — so the Polygon leg could not run at all,
and the AlphaVantage leg ran with `""`. A day where yfinance and Tiingo both fail would have taken
a green run to zero rows with no error, which is the silent-failure shape this audit exists for.

## Runtime evidence BEFORE the fix — green run 48570166736 (2026-12-10T14:38:02Z, `success`)

```
2026-12-10T14:39:04.2510053Z   TIINGO_API_KEY: ***
2026-12-10T14:39:04.2510340Z   MASSIVE_API_KEY:
2026-12-10T14:39:04.2510841Z   ALPHAVANTAGE_API_KEY:
2026-12-10T14:40:42.2908603Z   TIINGO_API_KEY: ***
2026-12-10T14:40:42.2908794Z   MASSIVE_API_KEY:
2026-12-10T14:40:42.2908989Z   ALPHAVANTAGE_API_KEY:
```

GitHub renders a populated secret as `***`; here two of three printed as empty strings inside a run
that concluded `success`. That is a measurement, not an inference from YAML.

## The change (PR #2119, squash `ada975cf`, 3 files, +16/−6)

| file | sites | was | now |
|---|---|---|---|
| `etf-bond-scanner.yml` | 2 (ETF + Bond jobs) | `secrets.MASSIVE_API_KEY` | `secrets.MASSIVE_API_KEY \|\| secrets.POLYGON_API_KEY` |
| `etf-bond-scanner.yml` | 2 | `secrets.ALPHAVANTAGE_API_KEY` | `secrets.ALPHA_VANTAGE_API_KEY` |
| `ai-model-portfolios-daily.yml` | 1 | `secrets.ALPHAVANTAGE_API_KEY \|\| ''` | `secrets.ALPHA_VANTAGE_API_KEY` |
| `h004-backtest.yml` | 1 | `secrets.ALPHAVANTAGE_API_KEY` | `secrets.ALPHA_VANTAGE_API_KEY` |

Env-var **names** are unchanged so no script edits were needed: `ohlcv_failover._alphavantage_key()`
(L54-55) and `tools/portfolios/prices.py:300` both read the env var `ALPHAVANTAGE_API_KEY`.
`ai-model-portfolios-daily.yml` had `|| ''`, which made the failure look deliberate — that is the
guard #2090 asked for in reverse: an empty default that hides a missing key.

`h004-backtest.yml` is **inert**: `tools/h004_inventory_surprise_roll_yield.py` reads EIA/FRED only.
The lookup is corrected because it is wrong, not because it changes that job's behaviour.

## Verification after merge — run 48764667851, `head_sha ada975cf…`, attempt 1, `success`

Dispatched with `-f merge=false` so the run writes no picks, isolating the env change.

```
2026-12-11T10:34:00.6146863Z   TIINGO_API_KEY: ***
2026-12-11T10:34:00.6147158Z   MASSIVE_API_KEY: ***
2026-12-11T10:34:00.6147434Z   ALPHAVANTAGE_API_KEY: ***
2026-12-11T10:34:20.4179836Z 2026-12-11 10:34:20,417 [__main__] INFO: ETF data fetched: 80/80 symbols
2026-12-11T10:34:20.5538499Z 2026-12-11 10:34:20,553 [__main__] INFO: ETF Scanner complete: 12 total signals
2026-12-11T10:35:44.6883867Z   TIINGO_API_KEY: ***
2026-12-11T10:35:44.6884185Z   MASSIVE_API_KEY: ***
2026-12-11T10:35:44.6884519Z   ALPHAVANTAGE_API_KEY: ***
2026-12-11T10:35:47.7531932Z 2026-12-11 10:35:47,752 [__main__] INFO: Bond data fetched: 14/14 symbols
2026-12-11T10:35:50.6146040Z 2026-12-11 10:35:50,614 [__main__] INFO: FRED data fetched: 10/10 series populated
2026-12-11T10:35:50.6498912Z 2026-12-11 10:35:50,649 [__main__] INFO: Bond Scanner complete: 5 total signals
```

Three of three now print `***`, and `MASSIVE_API_KEY: ***` is proof the `POLYGON_API_KEY` alias is
what fills it — there is still no `MASSIVE_API_KEY` secret in the store. No `##[error]` or
`Traceback` in either job.

## Evidence class

`log-verified` for every env value and data count above (run-zip endpoint, `GET /actions/runs/{id}/logs`);
`artifact` for the merged tree read back from `origin/main`. **Not** verified: that the key behind
`ALPHA_VANTAGE_API_KEY` is still live on the free tier — only that the secret resolves. No run has
needed that leg yet (yfinance/Tiingo answered first), so the first real proof will come the day it
is used.

## Re-derived undefined-secret census (post-merge `main`, method stated so it can be checked)

Counting `secrets.NAME` occurrences **inside `${{ … }}` expressions only** across the 451 files under
`.github/workflows/` (so `tools/check_literal_secrets.py`'s `secrets.py` and a `secrets.X` in prose
do not count), minus `GITHUB_TOKEN`:

| | pre-merge `d1c2d1f1` | post-merge `ada975cf` |
|---|---|---|
| distinct secret names referenced | 164 | 163 |
| names not in the store | 84 | **83** |
| occurrence-sites of undefined names | 217 | **213** |

Counts are per occurrence, which is why they are larger than #2116's table — that table's "refs"
column mixes file counts with occurrence counts (e.g. `DB_NAME_STOCKS` is listed as 2 refs but
appears in 15 files). Per-name detail is reproducible from `undef_post.json`.

Two findings that change how the remaining 83 should be triaged:

1. **`DB_HOST_STOCKS` / `DB_USER_STOCKS` / `DB_NAME_STOCKS` (64 sites, 17 files) are mostly benign.** 58 of
   the 64 sites carry a `||` literal fallback (the `mysql.50webs.com` pattern); only
   `strategy-hub-db-publish.yml:51-53,67-69` has none, and that workflow is green hourly because
   `DB_PASSWORDS_JSON` carries the full connection map. Calling these "undefined secrets" without
   that qualifier overstates the defect by an order of magnitude.
2. **No undefined name is confined to `.retired`/`.draft`/`.disabled` files** — all 83 appear in at
   least one schedule-eligible `.yml`. 69 appear only in live `.yml` (103 sites); the other 14 are
   mixed (110 sites). So the backlog is real, but the cheap wins are the 58 fallback-covered sites,
   which need no secret at all — just a comment or a rename to a variable.

## Tooling notes

- `actionlint` clean on `etf-bond-scanner.yml` and `ai-model-portfolios-daily.yml`; `h004-backtest.yml`
  reports one shellcheck `SC2012` **present on the base blob too** (verified by linting
  `d1c2d1f1:.github/workflows/h004-backtest.yml` separately) — pre-existing, not introduced.
- Branch protection is off on this repository (`GET /branches/main/protection` → 404), so the merge
  did not wait on `test (3.12)`; every lint/guard/secret-scan check on the head sha was green first.
- Secret store sits at exactly 100 (the API cap), which is why the fallback/rename route is the only
  available fix for the rest of the backlog — nothing new can be created.
