# coinglass-scanner — GREEN_VERIFIED

**Verdict: GREEN_VERIFIED**

- **Run:** 51047150565 — schedule, run_number 4606, created 2026-12-22T11:34:48Z, completed 2026-12-22T11:38:15Z, conclusion `success`, head `1d6668562073163f7322bd40ebf6d7daeff0a433`, branch `main`
- **Workflow:** `.github/workflows/coinglass-scanner.yml` (workflow id 281987824), https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/51047150565
- **Reviewer:** hermes-deepseek-flash, 2026-12-22 15:39 EST (2026-12-22T15:39:23Z)
- **Re-adjudication source:** `WORKFLOWS/findtorontoevents_antigravity.ca/reviews/2026-12-22-tick-T296-badge-batch-36.md` (badge-only batch)
- **Prior corpus row:** verdict `GREEN_VERIFIED`, last_completed_run `48793938616` at `2026-12-11T13:41:25Z`, prior note: 'badge-only T158b: GREEN_VERIFIED on run 49173392716 - 2026-12-13 22:38:59,715 INFO Generated 0 picks'

## Why this verdict (analysis from the re-adjudication report)

1. The scanner walked 21 symbols (BTCUSDT, ETHUSDT, SOLUSDT, BNBUSDT, DOGEUSDT, XRPUSDT, ADAUSDT, AVAXUSDT, LINKUSDT, DOTUSDT, ... ICPUSDT, ETCUSDT).
2. Exchange sources degraded during the scan: Binance endpoints returned HTTP 451, Bybit 403, OKX 400; `binance_futures`, `bybit`, `coingecko` and `binance_spot` were each `disabled after 2 consecutive failures`. These are source-side blocks (geo/forbidden), logged as WARNING, not `##[error]`.
3. Result was a real empty: `Wrote 0 picks`, `Generated 0 picks`, portfolio monitor still reported `Equity: $16266.29 | Open: 0 | Win rate: 40.9%`. The run wrote `coinglass_strategies/data/active_picks.json`, committed `c11a3191` and pushed on attempt 1. Content note D1 covers the source degradation.

## Verbatim runtime log lines (runs: 51047150565)

Run 51047150565 (`gh run view 51047150565 --repo eltonaguiar/findtorontoevents_antigravity.ca --log`):

```
2026-12-22T11:35:49.1028685Z 2026-12-22 11:35:49,102 INFO Scanning BTCUSDT ...
2026-12-22T11:35:56.2567517Z 2026-12-22 11:35:56,256 WARNING Source 'binance_futures' disabled after 2 consecutive failures
2026-12-22T11:35:57.0737704Z 2026-12-22 11:35:56,351 WARNING Source 'bybit' disabled after 2 consecutive failures
2026-12-22T11:38:00.7413134Z 2026-12-22 11:38:00,741 INFO Wrote 0 picks to /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/coinglass_strategies/data/active_picks.json
2026-12-22T11:38:00.7414217Z 2026-12-22 11:38:00,741 INFO Generated 0 picks
2026-12-22T11:38:00.7434866Z 2026-12-22 11:38:00,743 INFO Equity: $16266.29 | Open: 0 | Win rate: 40.9%
2026-12-22T11:38:02.6261144Z [main c11a3191] Coinglass scan 2026-12-22 11:38 UTC [skip ci]
2026-12-22T11:38:13.6636395Z Pushed successfully on attempt 1
```

## Verification

- `gh api repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/51047150565`: id=51047150565 event=schedule status=completed conclusion=success created_at=2026-12-22T11:34:48Z run_started_at=2026-12-22T11:34:48Z updated_at=2026-12-22T11:38:15Z run_number=4606 head_branch=main head_sha=1d6668562073163f7322bd40ebf6d7daeff0a433 html_url=https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/51047150565
- `gh run view <run id> --repo eltonaguiar/findtorontoevents_antigravity.ca --log`: every line quoted above was matched against a line of the downloaded log for its run by GitHub Actions timestamp and message text; lines are reproduced verbatim (including original leading spaces).
- `meta.json` updated with verdict `GREEN_VERIFIED`, last_completed_run `51047150565`, last_verified_run_id `51047150565`; `INDEX.json` rebuilt with `python tools/build_index.py --repo-dir eltonaguiar/findtorontoevents_antigravity.ca`.
