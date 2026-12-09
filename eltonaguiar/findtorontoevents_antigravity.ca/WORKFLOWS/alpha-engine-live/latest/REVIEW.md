# alpha-engine-live — COST_DEFECT (Q2)

**Review:** 2026-12-08 22:09:07 (hermes, live run data + workflow artifacts)

**Verdict:** Genuine compute cost, not waste — but the single largest continuous
scanner spend in the fleet. 53.0 min/run avg × 106 runs = 5,620 min in the
2026-12 window, 0.0% failure. Every-2-hour cron at :25, 90-min job cap.

**What it does:** Full autonomous scan cycle (scanner + 17-min MySQL sync +
enhanced data feeds + ML training + commit). Green, zero failures.

**Levers (in order):**
1. Self-hosted runner — `inputs.runner` already supports it; when the local
   machine is on, runs are free and the 2h cadence fits.
2. Delta-only MySQL sync ('Phase B' already commented in the file as a future PR)
   would cut ~17 min/run ≈ 32% of runtime.
3. If both land, halve cadence or keep 2h for freshness.

**Re-verify:** next window shows minutes/run < 40 after Phase B, or zero hosted
minutes when the self-hosted runner is primary.
