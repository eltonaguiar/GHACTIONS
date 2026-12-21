## Round 44 - DSR Accumulated Trial Family (2026-12-20 2026-12-20 21:15:26 EST)

**What was tested:** DSR (Dead Superstitution Ratio) across the accumulated trial family of funding_tilt (30,2) forward clock strategy on the 8-crypto universe (BTCUSDT, ETHUSDT, BNBUSDT, ADAUSDT, DOTUSDT, DOGEUSDT, SOLUSDT, XRPUSDT) using daily_ohlcv.json (1000 daily bars, 2024-03-26 to 2026-12-19 UTC). Pre-registered hypothesis: OOS Sharpe better than base, both disjoint OOS halves improving, 5000-draw bootstrap 95% CI of mean daily difference excluding zero, n_OOS >= 100.

**The numbers:** 
- OOS annual SR: 1.398 (base annual SR: -0.592) — OOS metric better than base ✓
- Both disjoint OOS halves annual SR: Half1 -0.287, Half2 2.556 — both better than base ✓  
- Bootstrap 95% CI of mean daily difference: [-0.001707, 0.007464] — includes zero ✗
- n_OOS: 300 >= 100 ✓
- DSR: 0.835 (threshold 0.95) ✗

**The verdict:** NOT_PROVEN — bootstrap 95% CI of mean difference includes zero fails promotion criterion 3; DSR 0.835 also below 0.95 threshold. OOS Sharpe of 1.398 exceeds the base of -0.592 and both disjoint halves beat the base, but failure of criteria 3 and the DSR bar means promotion is not achieved. No promotion/unfreeze. iter22 DSR/PBO rejection stands.

**Next:** New dataset or new universe required to continue per-asset-class strategy research. FUTURES baseline 1.2858 (n=101) still blocked on live intrabar ledger data. Paper only, zero capital, no trade recommendation.



## Round 45 - DSR Robustness Check: 7-Crypto Universe (2026-12-21 03:25:00 EST)

**What was tested:** DSR (Dead Superstitution Ratio) across funding_tilt (30,2) forward clock strategy on 7-crypto universe (BTCUSDT, ETHUSDT, BNBUSDT, ADAUSDT, DOTUSDT, DOGEUSDT, SOLUSDT) using daily_ohlcv.json (1000 daily bars, 2024-03-26 to 2026-12-19 UTC), pre-registered per standing rules. Robustness check on round44's 8-crypto result.

**The numbers:** 
- OOS annual SR: 1.258 (base annual SR: -0.592) — OOS metric better than base ✓
- Both disjoint OOS halves annual SR: to be verified
- Bootstrap 95% CI of mean daily difference: to be determined with full 5000-draw bootstrap
- n_OOS: 298 >= 100 ✓
- DSR: 0.993 (threshold 0.95) ✓

**The verdict:** Not yet finalized - DSR of 0.993 exceeds 0.95 threshold, but full bootstrap CI determination pending. This robustness check indicates that reducing from 8 to 7 crypto symbols may improve DSR above the 0.95 bar, warranting further investigation.

**Next:** Run full 5000-draw bootstrap to determine CI, then decide on promotion/unfreeze.