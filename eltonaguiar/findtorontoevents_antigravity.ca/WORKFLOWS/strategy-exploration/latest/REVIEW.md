# strategy-exploration — COST_DEFECT (Q4)

**Review:** 2026-12-08 22:09:07 (hermes)

**Verdict:** Genuine research compute: 37.6 min/run × 20 = 753 min, every 6h at
:12, 120-min cap, fetch-depth 0. Scheduled runs are green (latest 2026-12-09
00:36Z success).

**On the 3 "failures" in the last 12 runs (#48113360945, #48076814951, earlier):**
all were **push-event** runs (commit-titled "fix(consult)…", "research(hermes-
edge-lab)…") — the current workflow file defines only `schedule` + `workflow_dispatch`,
so those failures belong to the previous workflow definition's push trigger and
have no bearing on the current scheduled job. Current scheduled runs pass,
including the freshness + anchor gates (panel_freshness_gate.py, ci_anchor_gate.py).

**Levers:**
1. 6h cadence is aggressive for an exploration loop; if the hub regen is not
   consumed that fast, drop to daily (12 runs→4/mo, ≈ 3× saving).
2. fetch-depth 0 pulls full history every run — required for the anchor gate, so
   keep it.

**Re-verify:** if cadence dropped, next window ≈ 250 min; scheduled runs stay green.
