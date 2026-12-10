# DIRECTIVE 2026-12-10 — leaked-key work closed

Owner instruction: **close any "leaked key" related issues/tasks; focus on other tasks.**

Scope of the closure: #2081, #2077, PR #2074 (branch `fix/security/livetrader-key-sweep` retained).
Explicitly excluded: #1917 — MySQL 1045 from rotating runner IPs is a silent-failure defect, not a leak.

Every closure was commented on GitHub with the same clause: *closed as out of scope by owner directive — NOT because it is
fixed*. Nothing about these defects was repaired; they are deferred and documented.

Facts an agent should not re-derive (measured 2026-12-10):
- repo secret count **100**; no `SM_ADMIN_KEY`, no `MEME_SCAN_KEY`, no `*ADMIN*`, no `*SCANNER*`, no `SM_*`.
- `live_prices.php?action=fetch` -> `200 {"ok":true,"crypto_fetched":29,...}`; `daily_picks.php?action=all&snapshot=1` -> 200.
- the three .net live-monitor endpoints 500 with an **empty body**; the same three on .ca return 200 + JSON.
- the TORONTOEVENT_DB_* secrets were overwritten at **2026-12-10T13:12Z**; deploy 48552786920 (13:07Z) verified 200, the
  deploy after fails its own verify step.

Where work should go instead: issues #1984, #1972, #1966, #1931, #1917, #1843; PRs #2079, #2082, #2080, #2078; #1824 split.
