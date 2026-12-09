# Review stub — crypto-ohlcv-refresh.yml (CONDITION)

- **Repo / path:** `.github/workflows/crypto-ohlcv-refresh.yml` (73 lines, job `refresh`, ubuntu-latest)
- **Triggers:** schedule `52 */4 * * *` (every 4h; in-file: was */6, tightened so one skipped/delayed GitHub run still leaves bars <~5h vs 8h staleness gate) + workflow_dispatch
- **Given signature:** Q4, 48 runs, 360 min, `timeout:4` (~8.3% at snapshot)
- Note: push failures on `fix/ml-retrain-requirements-pin` are the known 0-job conflict-marker phantom (0.0 min) — ignored.

## Recent evidence (main)
Last 100 main runs (2026-11-23 → 2026-12-09): **100/100 success**, durations 7.3–12.4m.
| Run ID | Event | Conclusion | Wall | Created |
|---|---|---|---|---|
| 48265668877 | schedule | success | 9.5m | 2026-12-09T08:56Z |
| 48232197629 | schedule | success | 9.4m | 2026-12-09T04:56Z |
| 48200628258 | schedule | success | 12.4m | 2026-12-09T00:57Z |
| 48159283904 | schedule | success | 8.3m | 2026-12-08T20:55Z |

`status=failure&branch=main` returns **none**; latest cancelled = 44131419315 (2026-11-17, job 134209212028 ran full 25m timeout) — none since. Latest green log (48265668877): completes with `crypto_ohlcv fresh: OK` (09:05:51Z), but is noisy — ~800 `Binance HTTP error ... 451` WARNING lines as the script failovers across api/api1/api2/api3.binance.com per symbol. Failover works; it is also why runs take 9–12m of the 25m budget.

## YAML facts
- **concurrency:** `crypto-ohlcv-refresh`, `cancel-in-progress:false`.
- **timeout:** `timeout-minutes:25` (typical 9–12m; old Nov 17 timeout-kill consumed all 25m).
- **cache:** `setup-python cache:'pip'`; checkout `fetch-depth:1`. No actions/cache.
- **continue-on-error:** 0 — freshness assert is deliberately fail-LOUD (`::error crypto_ohlcv_stale` + exit 1 if latest bar >8h after refresh; in-file notes the old 12h threshold masked a Binance-451 geo-block no-op for hours).
- **External retries:** none in YAML — delegated to `tools/refresh_crypto_ohlcv.py` (step-labelled "3+ failover", idempotent upsert; `--top-symbols 150 --include-unresolved 200`, latter added 2026-12-06 for long-tail starvation). MySQL via pymysql (`connect_timeout` passed through in assert step). No per-request timeout visible in YAML.

## Classification: **RECOVERED**
Timeout cluster has ended: zero failures and zero cancellations in the last 100 main runs / ~16 days, vs `timeout:4` in the 48-run snapshot window and the Nov 17 25m kill. Documented cadence fix (*/6→*/4) plus in-script multi-host failover are in place, and the freshness assert fails loud rather than masking a dead ingestion.
Watch (not blocking): every green run still emits ~800 Binance-451 warnings and spends 9–12m failing over — if failover hosts degrade further, duration creeps toward the 25m cap and the Nov 17 timeout pattern returns. Trend run duration; consider a per-symbol request timeout inside `refresh_crypto_ohlcv.py` (outside this YAML) if durations climb.

## Evidence notes
- Runs (recent, main-100, status=failure/cancelled), Nov 17 cancelled job timing, latest green log grepped/counted (451 warnings, `fresh: OK`). No full log dumped.
