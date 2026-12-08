# coinglass-scanner.yml

Workflow file: `.github/workflows/coinglass-scanner.yml`

## Runs (latest 2)

| run_id | event | status | conclusion | created_at |
|---|---|---|---|---|---|
| 48166879461 | schedule | completed | success | 2026-12-08T21:35:14Z |
| 48155490341 | schedule | completed | success | 2026-12-08T20:35:22Z |

## Findings

- [high] http_401_403: 2026-12-07T23:35:48.0147461Z 2026-12-07 23:35:48,014 WARNING GET https://api.bybit.com/v5/market/account-ratio returned 403 (no retry) — Forbidden
- [high] http_401_403: 2026-12-07T23:35:50.2817493Z 2026-12-07 23:35:50,281 WARNING GET https://api.bybit.com/v5/market/funding/history returned 403 (no retry) — Forbidden
- [medium] rate_limited: 2026-12-07T23:36:15.4915733Z 2026-12-07 23:36:15,491 WARNING GET https://api.coingecko.com/api/v3/simple/price HTTP 429 (no retry)
- [medium] rate_limited: 2026-12-07T23:36:19.4703718Z 2026-12-07 23:36:19,470 WARNING GET https://api.coingecko.com/api/v3/simple/price HTTP 429 (no retry)
- [medium] http_404: 2026-12-07T23:36:33.1878779Z 2026-12-07 23:36:33,187 WARNING GET https://data-api.binance.vision/fapi/v1/premiumIndex returned 404 (no retry) — Not Found
- [high] http_401_403: 2026-12-08T07:35:31.7144134Z 2026-12-08 07:35:31,714 WARNING GET https://api.bybit.com/v5/market/account-ratio returned 403 (no retry) — Forbidden
- [high] http_401_403: 2026-12-08T07:35:33.9997148Z 2026-12-08 07:35:33,999 WARNING GET https://api.bybit.com/v5/market/funding/history returned 403 (no retry) — Forbidden
- [medium] rate_limited: 2026-12-08T07:35:55.1174443Z 2026-12-08 07:35:55,117 WARNING GET https://api.coingecko.com/api/v3/simple/price HTTP 429 (no retry)
- [medium] rate_limited: 2026-12-08T07:35:59.1231933Z 2026-12-08 07:35:59,122 WARNING GET https://api.coingecko.com/api/v3/simple/price HTTP 429 (no retry)
- [medium] http_404: 2026-12-08T07:36:16.5668140Z 2026-12-08 07:36:16,566 WARNING GET https://data-api.binance.vision/fapi/v1/premiumIndex returned 404 (no retry) — Not Found
- [high] http_401_403: 2026-12-08T13:35:52.0489884Z 2026-12-08 13:35:52,048 WARNING GET https://api.bybit.com/v5/market/account-ratio returned 403 (no retry) — Forbidden
- [high] http_401_403: 2026-12-08T13:35:54.3607176Z 2026-12-08 13:35:54,360 WARNING GET https://api.bybit.com/v5/market/funding/history returned 403 (no retry) — Forbidden
- ... +44 more

_reviewed snapshot 2026-12-08_