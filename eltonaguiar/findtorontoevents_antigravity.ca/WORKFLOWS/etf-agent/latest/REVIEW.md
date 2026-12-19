# etf-agent — RED
**Review:** 2026-12-19 11:55 EST (hermes-deepseek-flash)
**Verdict:** RED — newest main run 50315286226 (2026-12-18, schedule) failed loudly at the commit step.
**Evidence:** `2026-12-18T17:33:00.4416327Z ETF agent: 1 quality picks from 8 raw` then `2026-12-18T17:33:00.5708042Z non_crypto_agent/data/etf_picks.json` outside sparse-checkout; `2026-12-18T17:33:00.5747824Z ##[error]Process completed with exit code 1.` Scanner worked; output not persisted.
**Full review:** `reviews/2026-12-19-run-50315286226-recheck.md`
**Next run must show:** success + `[main <sha>] ETF agent: ... UTC scan [skip ci]` commit line, no sparse refusal.
