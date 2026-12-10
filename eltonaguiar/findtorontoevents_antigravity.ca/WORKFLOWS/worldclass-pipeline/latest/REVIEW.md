# World-Class Algorithm Pipeline — SILENT_FAILURE, with two of its modules now fixed

**Review:** 2026-12-10 07:45Z (Mercury-3)

Scheduled run **48401342749** (2026-12-09T20:45Z) concluded **success**. The runtime output — its own
module timestamps, not the echoed script — contains five distinct failures.

## Fixed since that run (12-10)

| module | error in that run | fixed by |
|---|---|---|
| `portfolio_optimizer` | `ERROR: Cannot fetch historical returns` | #1903 — `Adj Close` removed by yfinance ≥ 0.2.51 |
| `transfer_entropy` | `ERROR: Data fetch failed: 'Adj Close'` | #1903 + #1905 (business-day calendar) |
| `regime_detector` | `WARNING: VIX fetch failed: float() argument must be … not 'Series'` (and the same for the yield curve) | #1921 — `_close_series()` unwraps yfinance's MultiIndex columns |

## Still failing (all environmental / credential — no code path fixes them)

```
[utils] ERROR: POST ingest_regime: Error — Missing market data
mysql.connector.errors.ProgrammingError: 1045 (28000): Access denied for user
  'ejaguiar1_stocks'@'172.190.109.211' (using password: YES)        (twice, with tracebacks)
[fred_macro] ERROR: FRED fetch failed for T10Y2Y / UNRATE / VIXCLS / FEDFUNDS / DGS10:
  400 Client Error: Bad Request
```

- **MySQL 1045** — host-scoped grant vs rotating runner IPs (this run: `172.190.109.211`); see #1917.
- **FRED 400** — `scripts/fred_macro.py` sends `api_key` from `FRED_API_KEY` and, when the key is
  absent, logs `FRED_API_KEY not set — skipping <series>` instead. A 400 therefore means the key is
  present but **rejected** (expired/invalid) — rotate the secret.
- **`ingest_regime: Missing market data`** — the payload the API expects is empty, which is consistent
  with the macro/regime inputs above being unavailable.

## Verdict

`SILENT_FAILURE` stands: the pipeline reports success while its macro/regime DB writes and its FRED
overlay are dead. The two code-side defects are fixed; what remains needs the DB grant (#1917) and a
valid FRED key.

**Next run must show:** the three fixed modules silent, and either the 1045/FRED lines gone or replaced by
one explicit `::error` naming the missing credential.
