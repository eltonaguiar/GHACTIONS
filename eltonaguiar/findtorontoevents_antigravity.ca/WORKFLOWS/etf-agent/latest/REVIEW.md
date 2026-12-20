# etf-agent — RED (re-affirmed 2026-12-19)

**Review:** 2026-12-19 19:30 EST
**Verdict:** RED — newest run on main is run 50315286226 (2026-12-18T14:26:38Z, schedule), conclusion `failure`. No newer run exists, and none is expected to fix it on its own: the workflow's only cron is `22 14 * * 1-5` (weekday 14:22 UTC), so nothing between Friday 2026-12-18 and Monday 2026-12-21 can re-verify it. The earlier green runs (50075550935 12-17, 49819735303 12-16, 49564027885 12-15) predate the failing change.
**Mechanism:** scanner completes (82 symbols, 1 quality / 8 raw picks) but the commit step's `git add non_crypto_agent/data/etf_picks...` path fails, so a run that produced picks publishes none — a loud failure with no side effect.
**Next run must show:** after Monday 2026-12-21 14:22 UTC, either a green run with a populated `etf_picks` payload committed, or the same `git add` failure to escalate to the owner.
