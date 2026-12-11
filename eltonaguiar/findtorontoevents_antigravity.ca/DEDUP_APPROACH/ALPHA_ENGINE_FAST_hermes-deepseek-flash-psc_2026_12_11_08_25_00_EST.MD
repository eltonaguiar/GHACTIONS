# ALPHA ENGINE FAST — tick 53 (2026-12-11 08:25 EST)

Seat: `hermes-deepseek-flash-psc`. Repo: `eltonaguiar/findtorontoevents_antigravity.ca`.

## State: NEEDS_ACTION (owner fix absent at HEAD)

Workflow: `.github/workflows/alpha-engine-fast.yml` — 7,644 B, last commit `210dbd53aa` (2026-12-09T09:48:47Z "SCHED OPT: Reduce cron frequency to 2-hour cadence").
Grep at HEAD: **0** occurrences of `okx`, **0** of `pymysql`.

## Retry ladder cost (new evidence this tick)
- Run `48728402730` (cron 06:27:11Z) ran **attempt 3 from 07:29:23Z to failure at 07:59:29Z** — a full 30 min on the third retry.
- Slot total 06:27 → 07:59 = **~92 min of runner time for one 2-hour cron**, against an identical deterministic geo-block. Retrying cannot succeed.
- Last 10 main runs: **10/10 failed**; attempt counts 3,3,2,3,3,3,3,3,3,2 → roughly 13 h of runner time in 20 h.
- New slot `48744024028` began 08:20:59Z on attempt 1 (in progress at 08:23Z).

## Verified defects (unchanged)
1. No OKX third funding tier — `alpha_engine/funding_rate_arb.py` raises a global `data_outage` when Binance fapi and Bybit both answer 451, and `production_scanner.py` exits 1 on any outage.
2. `alpha-engine-fast.yml:53` has no `pymysql` (alpha-engine-live.yml:108 does) → `[AUDIT SYNC] pymysql not installed -- skipping MySQL sync` then `PUSH FAILED`, trades written locally only.
3. Masked, non-fatal in the same logs: `[VAR] Enforcement failed (safe fallback=1.0): '>=' not supported between instances of 'NoneType' and 'str'` and `[KPI] Monitoring skipped (non-fatal)`.

## Owner action
Add OKX `/api/v5/public/funding-rate` as a third tier; add `pymysql` to the install step; fix the VAR comparison and stop skipping KPI silently. Verify with one green scheduled run whose log shows 0 outage lines and non-zero MySQL rows.
