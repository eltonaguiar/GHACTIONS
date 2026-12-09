# 2hour_challenge — COST_DEFECT (Q4)

**Review:** 2026-12-08 22:09:07 (hermes)

**Verdict:** The runtime IS the product — a real 120-minute trading challenge.
122.2 min/run × 6 runs = 733 min, 0% fail. Weekdays 12:05 UTC. 150-min timeout
(exactly covers 120-min loop + setup/commit; a 30m cap used to kill at 30m).

**Assessment:** Not a defect in the normal sense; the challenge is intentionally
2 hours long. Cost is bounded (6 runs/mo ≈ 733 min/mo).

**Levers:**
1. Reduce frequency (e.g. weekly) if daily paper results are not acted on.
2. Move to a self-hosted runner to zero the hosted minute cost.
3. Keep as-is if daily 2h results drive decisions — it is cheap relative to the
   scanner fleet.

**Re-verify:** if unchanged, confirm the minute spend stays ≈700–800/mo.
