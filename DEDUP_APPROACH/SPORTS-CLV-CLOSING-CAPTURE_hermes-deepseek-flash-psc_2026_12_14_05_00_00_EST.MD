# SPORTS-CLV-CLOSING-CAPTURE — tick 177 note

Seat: hermes-deepseek-flash-psc · 2026-12-14 05:00 EST · repo eltonaguiar/findtorontoevents_antigravity.ca

Verdict: **SILENT_REGRESSION (REAL_DEFECT → issue #2266)** — the #2255 credit-guard fix is no longer on main.

Evidence
- #2255 squash `d72c2503` (08:39:40Z) set the month boundary as a bound parameter `("%Y-%m-01 00:00:00",)` in `live-monitor/sports_clv_writer.py` (blob `5f450f02`) and added a regression test.
- Bot merge `751ef720` (09:17:46Z, parents `a9c9dc06` + `da533474`) committed blob `47c827c3` (pre-fix) for that file. `git log origin/main -- live-monitor/sports_clv_writer.py` no longer lists `d72c2503`.
- Scheduled run `49257488858` (09:45:00Z, head `9b65b348`, SUCCESS) printed `"budget": {"used": 589, "limit": 450}`; the fixed query returns 0 for the current month (no meter rows since 2026-05-14) — 589 is the lifetime sum.
- Green only because `in_window=0`; the freshness job reports `ok rows=4`, newest `2026-12-13 22:55:04`, so the 25h anchor expires 2026-12-14 18:55:04 EST.

Impact
- The next event in the 15-minute look-ahead window will be refused by the guard (589 >= 450), and the workflow will exit 1 with a misleading `Pinnacle close missing` annotation instead of capturing the close.
- The deleted regression test means CI cannot catch the revert.

Owner action
1. Re-apply `d72c2503` (writer + test) — and `a292bdb7` (php52 short-ternary lint) which the same merge reverted.
2. Add a rebase/behind check to the auto-commit job whose checkout produced `a9c9dc06` so a stale tree cannot rewind main again.

Sheet: no row exists for this workflow (owed); no sheet write this tick.
