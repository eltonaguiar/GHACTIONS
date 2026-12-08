# audit-dashboard.yml

Workflow file: `.github/workflows/audit-dashboard.yml`

## Runs (latest 2)

| run_id | event | status | conclusion | created_at |
|---|---|---|---|---|---|
| 48163039009 | schedule | in_progress | None | 2026-12-08T21:15:07Z |
| 48128876395 | schedule | completed | success | 2026-12-08T18:19:49Z |

## Findings

- [high] http_401_403: 2026-12-08T16:59:20.7505830Z 2026-12-08T16:59:20 [WARNING] CryptoCompare failed: HTTP Error 401: Unauthorized
- [high] module_not_found: 2026-12-08T16:59:15.8191996Z 2026-12-08 16:59:15,818 [WARNING] combined_confidence: DXY regime fetch failed (No module named 'yfinance') — gate disabled
- [medium] missing_file: 2026-12-08T18:05:31.4170876Z [notice] audit_dashboard/data/dashboard_data.json: cannot read audit_dashboard/data/dashboard_data.json: [Errno 2] No such file or 
- [high] http_401_403: 2026-12-08T18:27:00.6300140Z 2026-12-08T18:27:00 [WARNING] CryptoCompare failed: HTTP Error 401: Unauthorized
- [medium] http_404: 2026-12-08T18:55:52.6698434Z HTTP Error 404: {"quoteSummary":{"result":null,"error":{"code":"Not Found","description":"Quote not found for symbol: XAUUSD"}}}
- [medium] http_404: 2026-12-08T18:55:53.1990617Z HTTP Error 404: {"quoteSummary":{"result":null,"error":{"code":"Not Found","description":"Quote not found for symbol: XAUUSD"}}}
- [medium] http_404: 2026-12-08T19:03:46.2777041Z 2026-12-08T19:03:46 [ERROR] HTTP Error 404: {"quoteSummary":{"result":null,"error":{"code":"Not Found","description":"Quote not fou
- [high] module_not_found: 2026-12-08T18:57:32.1043054Z [gatekeeper] ab_router import failed — A/B disabled: ModuleNotFoundError("No module named 'ml_gatekeeper'")
- [high] module_not_found: 2026-12-08T19:03:49.6518463Z 2026-12-08T19:03:49 [INFO] fredapi failed for DTWEXBGS: No module named 'fredapi'
- [high] module_not_found: 2026-12-08T19:03:49.6525788Z 2026-12-08T19:03:49 [INFO] pandas_datareader failed for DTWEXBGS: No module named 'pandas_datareader'
- [medium] timeout: 2026-12-08T18:45:54.4352137Z         return (name, 1, "", "Timed out after 120s")
- [medium] empty_result: 2026-12-08T19:08:56.8562641Z 2026-12-08T19:08:56 [WARNING] cot_lag_corrector: DB fetch returned no rows. err=None
- ... +1 more

_reviewed snapshot 2026-12-08_