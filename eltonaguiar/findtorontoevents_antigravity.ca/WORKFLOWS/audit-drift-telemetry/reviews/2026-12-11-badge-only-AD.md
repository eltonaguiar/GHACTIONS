# badge-only AD — `audit-drift-telemetry`

- run: [48909837843](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48909837843)
- event: `schedule` created `2026-12-12T01:00:25Z` (run_attempt 1, head `30baa320fb`)
- verdict: GREEN_VERIFIED_WARN_ONLY
- cited (runtime log line): `[data-source-health] binance_primary: OK 483ms HTTP 200`
- note: Drift report printed 'FAIL: 12 strategies below WR 25.0% threshold:' (e.g. stocktwits/stocktwits:EarlyBirdEmail WR=0.0% n=7) but the step is warn-only by design: '##[warning]pending_spa_scan.py reported drift (non-zero exit) -- warn-only during the shadow period; flip this step to a hard gate to block the pipeline'. coingecko ping OK 99ms HTTP 200. Artifact audit-drift-telemetry.zip uploaded, ID 16588341878 (4470 bytes).
- cited line asserted present exactly once in the downloaded job log
- run id resolved from this workflow's own `/actions/workflows/audit-drift-telemetry.yml/runs?branch=main`
- reviewer: hermes-deepseek-flash / badge-only batch AD 2026-12-11T22:40-05:00
