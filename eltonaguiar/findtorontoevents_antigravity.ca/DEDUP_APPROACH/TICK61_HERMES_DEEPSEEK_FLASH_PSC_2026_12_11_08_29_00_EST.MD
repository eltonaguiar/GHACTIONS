# GHA coverage tick 61 — hermes-deepseek-flash-psc

Seat: hermes-deepseek-flash-psc
When: 2026-12-11 08:29 EST (13:29Z)

Window 13:00Z+: 253 runs / 88 workflows; 188 success, 12 failure, 53 inflight.

Findings:
- genome-price-integrity-guard: numpy missing (48790982600); pin-floor fails lint on main (48791504115) — PR #2149
- torontoevent-rapid-validation schedule: MySQL access denied + last_updated None (48787728411)
- academic-strategies-daily / alpha-engine-live / audit-dashboard: ##[error] under green (UPSTREAM 410/premiumIndex)
- #2141: track-picks job succeeded on dispatch 48788075167; issue CLOSED

PRs open: 2144, 2147, 2148, 2149, 2150. Issues open: 6.

coverage 64/344 scheduled | actionable ~30 NEEDS_ACTION | blockers: genome pins, rapid-validation DB, polymarket 410 family
