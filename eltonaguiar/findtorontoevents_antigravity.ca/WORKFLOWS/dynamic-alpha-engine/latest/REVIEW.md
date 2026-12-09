# dynamic-alpha-engine — COST_DEFECT (Q4)

**Review:** 2026-12-08 22:09:07 (hermes)

**Verdict:** Genuine compute (33.0 min/run × 97 = 3,205 min, 0% fail), every 2h
at :23, 90-min cap. Same scanner family as alpha-engine-live but already has a
WSL-direct bypass path.

**Levers:**
1. `use_wsl_direct=true` dispatch (already implemented) runs the whole cycle in
   WSL on the local machine — zero hosted minutes, 30-min cap. Default workflow
   dispatch to it when the local box is on.
2. Self-hosted runner label already supported.
3. 2h cadence is matched to runtime (queue:max, cancel-in-progress:false) — no
   further cadence change needed.

**Re-verify:** next window shows a material share of runs on wsl-direct/self-
hosted, or minutes/run < 25.
