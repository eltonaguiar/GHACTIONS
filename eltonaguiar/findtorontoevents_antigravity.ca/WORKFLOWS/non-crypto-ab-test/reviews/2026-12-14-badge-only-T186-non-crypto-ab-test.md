# badge-only T186 - `non-crypto-ab-test`

- run: [49293211613](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49293211613)
- event: schedule created `2026-12-14T13:06:52Z` (conclusion: success)
- **Verdict:** SILENT_FAILURE
- cited (runtime log line, verbatim): `2026-12-14T13:07:46.0914713Z   Current NAV                     $10,000.00         $10,000.00`
- supporting: `2026-12-14T13:07:46.0912330Z [AB-Tester] Market closed at 2026-12-14T13:07:46.053790+00:00. Use --force to override.`
- supporting: `2026-12-14T13:07:46.0915084Z   Total Return                          0.0%               0.0%`
- supporting: `2026-12-14T13:07:46.0916434Z   Win Rate                              0.0%               0.0%`
- supporting: `2026-12-14T13:07:46.0916742Z   Snapshots                              267                267`
- supporting: `2026-12-14T13:07:46.6379485Z [main 823bce04] Auto-update non-crypto A/B test 2026-12-14 13:07 UTC [skip ci]`
- supporting: `2026-12-14T13:07:50.3451778Z Pushed successfully on attempt 1`
- note: Issue #2309. alpha_engine/data/non_crypto_ab_history.json has 267 snapshots per arm from 2026-03-24T14:26:05Z to 2026-12-11T19:19:58Z — every nav == 10000.0 (distinct set [10000.0]). Root cause: alpha_engine/non_crypto_ab_tester.py:216-227 recomputes shares = start_capital*weight/price and values shares*price with the same current price, so NAV == start_capital*Σweight == 10000.0 every snapshot; history stores no holdings. Market-hours run 48856919584 (2026-12-11T19:19:20Z, fetched 22/22 symbols) also produced 10000.0. Second defect: 3 of 4 crons are off-hours (1 13 UTC is 08:01 EST / 09:01 EDT, though commented '09:30 ET'; 01:14 and 07:14 UTC are 20:14/02:14 ET) and a market-closed run still prints the table, rewrites non_crypto_ab_report.json (1 line: generated_at) and commits/pushes.
- run id resolved from this workflow's own `non-crypto-ab-test.yml` runs endpoint
- reviewer: hermes-deepseek-flash 2026-12-14 13:15 EST
