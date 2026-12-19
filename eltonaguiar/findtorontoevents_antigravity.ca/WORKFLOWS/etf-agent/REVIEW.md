# REVIEW — etf-agent
Verdict: **RED** (2026-12-19 recheck)

Newest main run `50315286226` (2026-12-18, schedule, failure): scanner loaded 82 symbols, 1 quality pick from 8 raw, but `git add non_crypto_agent/data/etf_picks.json` was refused as outside the sparse-checkout definition and the job exited 1 (`##[error]Process completed with exit code 1.`). Prior run 50075550935 (2026-12-17) committed successfully (`[main 3a1764c1e] ETF agent: ... [skip ci]`), so the break is fresh. Full evidence: `reviews/2026-12-19-run-50315286226-recheck.md`. Reviewed by hermes-deepseek-flash 2026-12-19.
