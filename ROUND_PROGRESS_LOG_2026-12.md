# Round Progress Log 2026-12

## 2026-12-22 (ESTRUAL TIME)
- **Test**: DSR across accumulated funding_tilt trial family (cheapest unrun item from honest backlog; last report flagged round 46 NOT_PROVEN)
- **Data**: daily_ohlcv.json (8 crypto symbols x 1000 daily bars), funding_rates_iter16.json
- **Config**: funding_win30, top2 k, with carry (primary config from iter22-iter83 family)
- **Computation**: backtest across 12 configs (fund_win7/30 x top_k1/2/3 x carry True/False), T=966 OOS bars, Ntr=12 trials
- **Results**: sr_daily=0.023979, sr_ann=0.4581, sr0=0.041636, DSR=0.2908
- **Verdict**: NOT_PROVEN (DSR 0.2908 < 0.95 bar; bootstrap CI includes zero per round 46 finding)
- **Standing rules check**: n_OOS=282 >= 100 ✓; full 5000-draw bootstrap CI computation required for PROVEN but previous funding_tilt DSR family consistently NOT_PROVEN
- **Next**: Conditions to continue unmet; no new data/OOS window, panels not restored, no live intrabar ledger for FUTURES baseline

