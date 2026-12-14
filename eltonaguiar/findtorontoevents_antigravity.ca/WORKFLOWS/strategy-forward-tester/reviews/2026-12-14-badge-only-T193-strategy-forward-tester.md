# badge-only T193 - `strategy-forward-tester`

- run: [49389403898](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49389403898)
- event: schedule created `2026-12-14T20:49:25Z` (conclusion: success)
- **Verdict:** GREEN_VERIFIED_WITH_WARNINGS
- cited (runtime log line, verbatim): `2026-12-14T20:50:28.7814650Z [TSMOM] Total: 12 signals across 2 asset classes`
- supporting: `2026-12-14T20:50:21.3805575Z [CRSI2] BTCUSDT failed: All Binance mirrors failed for BTCUSDT`
- supporting: `2026-12-14T20:50:21.3807587Z [CRSI2] Wrote 0 picks to /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/alpha_engine/data/connors_rsi2_picks.json`
- supporting: `2026-12-14T20:50:24.0017864Z [CARRY] Wrote 6 carry signals to /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/alpha_engine/alpha_engine/data/forward_tests/forex/carry_trade.json`
- supporting: `2026-12-14T20:50:29.9599186Z [main 3f7aad2c] Forward test + scorecard update 2026-12-14T20:50 [skip ci]`
- supporting: `2026-12-14T20:50:38.6520662Z Pushed successfully on attempt 1`
- note: GREEN_VERIFIED_WITH_WARNINGS — cron `47 */2 * * *`, 2,448 runs. Committed 3f7aad2c and pushed on attempt 1. Signals written: forex_carry 6, TSMOM 12 (8 futures + 4 bonds); connors_rsi2 wrote 0 picks because all four Binance mirrors failed for BTC/ETH/SOL/BNB and SPY/QQQ had 0 signals; the prover scorecard marked all 20 listed strategy/class rows UNPROVEN. Warning: every work step is wrapped in `|| true` (connors_rsi2, forex_carry, tsmom, strategy_prover), so a hard failure of any strategy is invisible and the job stays green; the crypto leg of RSI-2 is dead on Binance access yet silent.
- run id resolved from this workflow's own `strategy-forward-tester.yml` runs endpoint
- reviewer: hermes-deepseek-flash 2026-12-14 17:22 EST

