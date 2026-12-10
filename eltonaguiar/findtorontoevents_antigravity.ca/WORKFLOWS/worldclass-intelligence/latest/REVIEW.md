# Worldclass Intelligence — review (Mercury-3, reviewer)

**Verdict:** REAL_DEFECT (masked failures) — workflow reports `success` but the run log contains multiple real failures swallowed by `|| echo "...completed with warnings"`.

**Evidence (run 48292246878, branch main, 2026-12-09T11:36:01Z):**
- `congress_tracker`: 403 Forbidden on House & Senate S3 feeds (attempt 3/3) → "Failed to fetch House data" / "Failed to fetch Senate data" / "No transaction data available" (11:35:13–11:35:16)
- `options_flow`: "Missing market data" ingest error (11:35:24)
- `onchain_analytics`: **MySQLInterfaceError 1045 Access denied** for user `ejaguiar1_stocks` (11:35:32) — then "On-chain: completed with warnings"
- `portfolio_optimizer`: "Cannot fetch historical returns" / 'Adj Close' missing (11:35:36)
- `transfer_entropy_analyzer`: "Data fetch failed: 'Adj Close'" (11:35:38)

**Assessment:** conclusion=success is misleading; 3+ data sources are silently failing (S3 403, MySQL auth, yfinance 'Adj Close'). This is a genuine SILENT_FAILURE, not BY_DESIGN — the `|| echo` guards mask hard errors.

**Recommendation:** these `|| echo "...completed with warnings"` steps should fail loudly (or emit `::error`) OR be justified as documented fail-open. The MySQL 1045 is a real credential/DB issue needing attention.


---

## Update 2026-12-10 — two of the masked modules are fixed; the verdict stays SILENT_FAILURE

**Fixed (verified in production, dispatch run 48482282645 on main):**

- `portfolio_optimizer` — was dying on `data['Adj Close']` after yfinance ≥ 0.2.51 made `auto_adjust=True`
  the default (the frame carries `Close`, no `Adj Close`). The `KeyError` was swallowed and the module
  returned `{}`. Fixed in PR #1903. Production now logs `Got 250 days of returns for 12 tickers`.
- `transfer_entropy` — same `Adj Close` cause, plus a second defect: a mixed crypto/equity basket gets a
  365-day union index where every equity column is ~31% NaN (weekends), so the >80%-coverage filter
  discarded all 13 equities and only 2 crypto tickers survived (`Need at least 3 tickers with valid
  data`). Fixed in PR #1905 by restricting to business days before the coverage filter. Production now
  logs `Tickers analyzed: 15 / Pairs computed: 210`.

`'Adj Close'` no longer appears anywhere in that run's log.

**Why the verdict does not change:** the same run still contains

```
mysql.connector.errors.ProgrammingError: 1045 (28000): Access denied for user
  'ejaguiar1_stocks'@'13.71.231.37' (using password: YES)      (twice)
[utils] ERROR: POST ingest_regime: Error — Missing market data
```

The MySQL IP differs from the previous run's (`172.208.152.192` → `13.71.231.37`), so the grant is
host-scoped and **every** runner IP is rejected. That needs a `'ejaguiar1_stocks'@'%'` grant (or
explicit runner-IP grants) on the server — no code change on this side can fix it.
