# Tick T380 - badge batch 75

Run time: 2026-12-26 02:39 EST (2026-12-26 07:39Z)
Scope: 8 workflow rows, alphabetical continuation after `news-video-healthcheck` (batch 74).
Verdicts: 7 GREEN_VERIFIED (2 with findings), 1 BY_DESIGN (dark row, no run possible).
Method: run id resolved per workflow from its own `gh run list --workflow <file> --branch main`; every log read with `gh run view <id> --log`; only timestamped runtime lines quoted (echoed `run:` blocks rejected).

| workflow | run id | verdict |
|---|---|---|
| no-stale-db-passwords | 51907953179 | GREEN_VERIFIED (finding) |
| non-crypto-ab-test | 51835182905 | GREEN_VERIFIED |
| now-scanner | 51913831199 | GREEN_VERIFIED (finding) |
| obi-snapshot | 51910854498 | GREEN_VERIFIED |
| operator-review-today | 51915107997 | GREEN_VERIFIED |
| ops-arm64-fleet-validation | - | BY_DESIGN (dark row) |
| ops-db-egress-probe | 50881698120 | GREEN_VERIFIED |
| ops-ftp-docroot-probe | 51668574933 | GREEN_VERIFIED |

## no-stale-db-passwords - 51907953179 - GREEN_VERIFIED (finding)
- Push-triggered guard (no cron), latest main run 2026-12-26 06:15, conclusion success. Runtime evidence: `2026-12-26T06:16:48.3520267Z No stale DB password literals found.`
- The checkout was real (62142 files updated), so the grep ran over the tree. Finding (narrow check): the pattern list covers only two placeholder forms - `password=["']stocks["']` and `password=["']backtests["']` (the `password=["` prefix is masked as `***` in the log) - and the grep is wrapped in `2>/dev/null || true`, so a grep error and a clean tree print the identical success line. A real hardcoded credential in any other shape (a literal value, a dict key, an env fallback) is invisible, and the step has no self-test proving it can fail.

## non-crypto-ab-test - 51835182905 - GREEN_VERIFIED
- Schedule, latest main run 2026-12-25 19:17, conclusion success. Runtime evidence: `2026-12-25T19:18:18.4294797Z [AB-Tester] Got prices for 22/22 symbols`; `2026-12-25T19:18:18.4298228Z   Current NAV                     $10,182.99         $10,939.34`; `2026-12-25T19:18:18.4302904Z   Leader: B (Aggressive)  (+$756.35)`; `2026-12-25T19:18:18.4304609Z [AB-Tester] Report saved to .../alpha_engine/data/non_crypto_ab_report.json`; `2026-12-25T19:18:19.1230001Z [main dfa11a6c] Auto-update non-crypto A/B test 2026-12-25 19:18 UTC [skip ci]` (2 files changed, 21 insertions(+), 11 deletions(-)); `2026-12-25T19:18:24.9370063Z Pushed successfully on attempt 1`.
- Observation: both arms show 14 snapshots only, yet publish Sharpe 8.07 / 9.91 - a very short sample behind very high ratios, so the leader (+$756.35) is not yet a meaningful edge. 22/22 symbols priced, so this is not a data-coverage caveat.

## now-scanner - 51913831199 - GREEN_VERIFIED (finding)
- Latest COMPLETED main run 2026-12-26 07:12 (a newer run 51916457596 was still `in_progress` at read time and was not used). Runtime evidence: `2026-12-26 07:14:45,8794790Z   [price] Sources responding: 1/3 - Binance=633, Bybit=0, CoinGecko=0`; `2026-12-26 07:14:51,5688056Z   Got 50 pairs`; `2026-12-26 07:15:47,3793156Z   Scanned 50 pairs in 55.8s`; `2026-12-26T07:15:47.6644834Z 2026-12-26 07:15:47,664 [INFO] Inserted 6 picks to MySQL`; `2026-12-26 07:15:48,1035142Z   SCAN COMPLETE - 6 signals found in 62.1s`; `2026-12-26T07:15:48.3981390Z [main 711f8e3f9b0] Rapid Fire scan 2026-12-26 07:15 UTC [skip ci]` (3 files changed, 340 insertions(+), 247 deletions(-)); `2026-12-26T07:15:54.3445074Z Pushed successfully on attempt 1`.
- Finding (price feeds): only 1 of 3 price sources answered - Bybit=0 and CoinGecko=0 - and the pick tracker then logged `2026-12-26 07:14:45,8795415Z   [price] no active symbols to price` with `Active: 0 | Newly closed: 0 | Total closed: 1762`. Every pick this workflow resolves (TP/SL/time exit) depends on the single remaining Binance source.
- Observation (strategy health, not a workflow defect): `2026-12-26 07:14:47,6767938Z   [WARNING]   KILLED strategy 'st_atr_vol_breakout': WR=3.5% after 2114 picks`; `2026-12-26 07:14:47,6767938Z   [WARNING]   KILLED strategy 'st_fear_greed_contrarian': WR=3.1% after 30338 picks`. The self-learning halved every bollinger_squeeze weight (`weight=0.50 -> conf 66% -> 33%`), so 6 of the raw 20 signals survived - all LONG - into MySQL.

## obi-snapshot - 51910854498 - GREEN_VERIFIED
- Hourly schedule, latest main run 2026-12-26 06:43, conclusion success. Runtime evidence: `2026-12-26T06:44:31.6253808Z Fetched OBI for 20 symbols`; `2026-12-26T06:44:37.5834090Z Pushed afa8aa014 on index-only attempt 1`.
- The stored workflow fetches `CRYPTO_PAIRS[:20]`, so 20 is the configured slice, not a partial failure - all 20 requested symbols came back. The commit is index-only by design (only `ml_crypto_predictor/enhanced_models/data/orderbook_cache/` is added) and landed on attempt 1.

## operator-review-today - 51915107997 - GREEN_VERIFIED
- Daily schedule (`30 7 * * *`), latest main run 2026-12-26 07:23, conclusion success. Runtime evidence: `2026-12-26T07:26:14.1269188Z seed OK: 2 pick(s)`; `2026-12-26T07:26:14.2025296Z OK wrote .../audit_dashboard/data/operator_review_today.json (6117B; picks=2)`; `2026-12-26T07:26:14.2900114Z schema OK: 2 pick(s), age 0.00h, ttl 24h`; `2026-12-26T07:26:14.9756036Z [main 912e6987bf1] chore(operator-review): daily manual-candidates snapshot n=2 [skip ci]` (1 file changed, 24 insertions(+), 24 deletions(-)); `2026-12-26T07:26:22.2392288Z Pushed successfully on attempt 1`.
- Fail-loud design is real here: the seed sanity check and the schema validation are separate steps, so a malformed seed or schema drift would exit non-zero rather than commit. The snapshot carries 2 picks only - a thin daily list, but it is the seed's content, not a workflow error.

## ops-arm64-fleet-validation - no run - BY_DESIGN (dark row)
- `meta.json`: `kind: dark`, `workflow_state: disabled_manually`, `last_completed_run: null`. Re-checked live this tick: `GET repos/.../contents/.github/workflows/ops-arm64-fleet-validation.yml` returns `{"message":"Not Found","status":"404"}` on main, while the actions API still registers it (`"name":"Ops - ARM64 fleet validation","state":"disabled_manually"`, id 431352262, updated 2026-12-08).
- No YAML on the default branch and a disabled state means no run can exist to cite - there is no job code to review. The row exists so the corpus counts reconcile with the live API; it is not a hidden green badge.

## ops-db-egress-probe - 50881698120 - GREEN_VERIFIED
- Dispatch-only probe on the self-hosted gx10 runner (`Runner name: 'gx10-arm64-linux-2'`, `Machine name: 'gx10-c9b9'`), latest run 2026-12-21 19:33, conclusion success. Runtime evidence: `2026-12-21T20:35:35.8281546Z egress public IP: 142.126.185.227`; `2026-12-21T20:35:35.9464619Z 162.210.101.70  mysql.50webs.com`; `2026-12-21T20:35:36.0435393Z TCP 3306: OK (connected from 192.168.2.52)`; `2026-12-21T20:35:36.2783114Z LOGIN: OK`; `2026-12-21T20:35:36.2783634Z   USER()         = ejaguiar1_stocks@10.123.0.229`; `2026-12-21T20:35:36.5926791Z DB_PASS_STOCKS   SET=yes  -> LOGIN OK`; `2026-12-21T20:35:36.5927480Z MYSQL_PASSWORD   SET=yes  -> LOGIN OK`.
- Relevant to open issue #1917 (1045 from rotating runner IPs): this proves both candidate password secrets authenticate and the failure mode described in the probe's own output is a non-empty-but-wrong `DB_PASS_STOCKS` shadowing a working `MYSQL_PASSWORD` - i.e. credential resolution, not IP, for any 1045 seen on a hosted runner.
- Caveat: dispatch-only, no cron, so the evidence is 5 days old; the egress IP and runner are the user's own host, not a GitHub-hosted IP.

## ops-ftp-docroot-probe - 51668574933 - GREEN_VERIFIED
- Dispatch-only FTP probe, latest run 2026-12-24 21:17, conclusion success. Runtime evidence: `2026-12-24T21:17:26.6517546Z kind=source  host_set=yes  user_set=yes  pass_set=yes`; `2026-12-24T21:17:26.6570313Z host_resolves_to_ip=162.210.101.60`; `2026-12-24T21:17:27.3328886Z drwxr-xr-x   11 1001731297 vusers             15 Dec 24 19:42 .`; `2026-12-24T21:17:27.3364648Z ***/findtorontoevents.ca` (pwd after `cd /findtorontoevents.ca`); a full `ls -la` of the docroot followed.
- The probe is read-only and has no assertion: green means "FTP login + listing worked", not "the layout is as expected". Its listing does show the docroot carrying stray material worth a separate look - `ZZZ_OLD_OFFLINE_2026-12-24/`, `fixwindows.50webs.org_OFFLINE_2026-12-24/`, `friendpair2.50webs.org_OFFLINE_2026-12-24/`, `.movies-db-private/`, `.fwd_cohort_cache.json` (1.1 MB) and `.htaccess` at 4093 B inside `/findtorontoevents.ca`. Also `set ssl:verify-certificate no` in the lftp script.
