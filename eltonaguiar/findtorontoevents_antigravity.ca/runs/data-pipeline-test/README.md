# data-pipeline-test.yml

Workflow file: `.github/workflows/data-pipeline-test.yml`

## Runs (latest 2)

| run_id | event | status | conclusion | created_at |
|---|---|---|---|---|---|
| 48128431309 | schedule | completed | success | 2026-12-08T18:17:35Z |
| 48058502817 | schedule | completed | success | 2026-12-08T12:19:46Z |

## Findings

- [high] http_401_403: 2026-12-08T12:21:33.5301169Z WARNING:data_fetcher_enhanced:bybit: Attempt 1 failed: bybit GET https://api.bybit.com/v5/market/instruments-info?category=spot 403
- [high] http_401_403: 2026-12-08T12:21:36.6381772Z WARNING:data_fetcher_enhanced:bybit: Attempt 2 failed: bybit GET https://api.bybit.com/v5/market/instruments-info?category=spot 403
- [high] http_401_403: 2026-12-08T12:21:42.7464418Z WARNING:data_fetcher_enhanced:bybit: Attempt 3 failed: bybit GET https://api.bybit.com/v5/market/instruments-info?category=spot 403
- [high] http_401_403: 2026-12-08T18:19:08.8737012Z WARNING:data_fetcher_enhanced:bybit: Attempt 1 failed: bybit GET https://api.bybit.com/v5/market/instruments-info?category=spot 403
- [high] http_401_403: 2026-12-08T18:19:11.9656661Z WARNING:data_fetcher_enhanced:bybit: Attempt 2 failed: bybit GET https://api.bybit.com/v5/market/instruments-info?category=spot 403
- [high] http_401_403: 2026-12-08T18:19:18.0405013Z WARNING:data_fetcher_enhanced:bybit: Attempt 3 failed: bybit GET https://api.bybit.com/v5/market/instruments-info?category=spot 403

_reviewed snapshot 2026-12-08_