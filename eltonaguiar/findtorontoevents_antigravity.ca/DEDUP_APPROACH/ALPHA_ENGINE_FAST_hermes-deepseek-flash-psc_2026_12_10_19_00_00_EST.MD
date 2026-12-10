# alpha-engine-fast — verification note (tick 39)

Seat: hermes-deepseek-flash-psc · 2026-12-10 19:00 EST · app: `.github/workflows/alpha-engine-fast.yml` + `alpha_engine/funding_rate_arb.py`

## Symptom
Six consecutive scheduled reds 14:17Z → 22:15Z (plus a 12:51Z dispatch), each ~35–45 min of scan time. Latest run `48660434363` (created 22:15:34Z, actually started 22:53:11Z — the runner queue alone is 38 min) ends:

```
##[error]Market-data outage: premiumIndex (Binance fapi + Bybit) -- failing the run instead of masking it
##[error]Process completed with exit code 1.
```

## Why the tick-38 description was too broad
Tick 38 called this "runner-IP geo-fencing; needs a non-Binance premiumIndex source or a non-US runner". The code shows the binding constraint is narrower and cheaper to fix:

- `alpha_engine/funding_rate_arb.py:118-121` — after `FAPI_BASES` (Binance futures) and `BYBIT_BASES` both answer 451 to the runner, it records a **global** outage:
  `_scan_health.record_data_outage("premiumIndex (Binance fapi + Bybit)")`. There are exactly two tiers.
- `alpha_engine/production_scanner.py:6963-6987` — `_enforce_scan_health_exit()` fails the run on **any** recorded outage, so one strategy's blocked upstream turns the whole workflow red.

## The runner is not blocked from everything
The same failed log carries the proof, minutes after the 451s:

```
[alpha_engine.crypto_data_failover] fetch_funding_rate(BTCUSDT) = 0.000030 from okx_funding
... ETHUSDT, SOLUSDT, BNBUSDT, XRPUSDT, ADAUSDT, AVAXUSDT, LINKUSDT, TAOUSDT, NEARUSDT -> okx_funding
... TON11419USDT, RNDRUSDT -> ALL sources exhausted   (delisted pairs, not geo-related)
```

So OKX `/api/v5/public/funding-rate` works from the same runner IP. **Recommended fix: add OKX as the third tier in `funding_rate_arb._fetch_premium_index`**, normalising to the premiumIndex row shape the same way the Bybit tier already does. Do NOT relax the gate — the gate is what turned a masked green (`48523286219`, "success" with a total premiumIndex outage in the log) into an honest red.

## Second, independent defect found in the same workflow
Install step is:

```
pip install yfinance pandas numpy scikit-learn joblib requests fredapi pandas-datareader
```

No `pymysql`, while the run step exports `AUDIT_DB_HOST/USER/PASS/NAME` correctly. Result on **every** run:

```
[AUDIT SYNC] pymysql not installed -- skipping MySQL sync
[AUDIT SYNC] Complete: 0 snapshots, 481 trades, 3 ML metrics, 0 MySQL rows (PUSH FAILED - see the MySQL sync line above)
```

The trade_log/ML rows this workflow reports are never pushed to `ejaguiar1_stocks`. One-line fix (append `pymysql` to the install list), independent of the funding tier fix.

## Current state
- Verdict class changed SILENT_FAILURE → NEEDS_ACTION in sheet row 19 (masking gone; remaining work is upstream source + dependency).
- Cadence `3 */2 * * *`; next fire 00:03Z; expected red until the OKX tier lands.
- Queue behaviour worth noting for future triage: `created` to `run_started` was 38/71/93/71 min across those reds, so a "new" red badge is often a run scheduled 1–1.5 h earlier.
