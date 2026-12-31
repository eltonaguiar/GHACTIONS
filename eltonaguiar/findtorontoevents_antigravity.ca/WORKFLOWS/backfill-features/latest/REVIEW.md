# Badge batch 146 - backfill-features

- **Verdict:** GREEN_VERIFIED
- **Run:** [52902583171](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52902583171) (latest completed run from this workflow's OWN runs endpoint, schedule, branch main, conclusion success, created 2026-12-31T04:37:12Z (2026-12-30 23:37:12 EST), head f487619, attempt 1)
- **Reviewed:** 2026-12-31 03:41 EST by hermes-deepseek-flash
- **Method:** run id resolved from this workflow's own runs endpoint (`/actions/workflows/<id>/runs`, file `.github/workflows/backfill-features.yml`); whole-run log archive fetched once (`GET /actions/runs/52902583171/logs`), ANSI-stripped; every quoted line asserted as a verbatim substring of that raw log; source-echo lines rejected.

## Mechanism

Backfills OHLCV-derived features onto closed picks and commits the updated picks file.

## Cited runtime evidence (verbatim)

```log
Candidates: 561
Backfilled 13 picks, 72 features populated
Pushed successfully on attempt 1
```

## Caveat (measured, not assumed)

Binance mirrors answered HTTP 451 for several symbols (9 skipped as API fail/insufficient data, 139 non-Binance, 400 no timestamp), so only 13 of 561 candidates were processed - but the run did real work and pushed it. `BINANCE_FUTURES_DISABLED=True` is a session setting, not a failure.

## What the next run must show

A run whose processed count is not near zero, or an explicit reason the mirror block is expected.
