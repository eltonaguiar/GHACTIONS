# ml-monthly-retrain — COST_DEFECT (Q4)

**Review:** 2026-12-08 22:09:07 (hermes)

**Verdict:** Cheapest of the set and genuinely necessary: 1 run this window, 43
min, 0% fail. 1st-of-month 04:51 UTC. 180-min job cap with 4 sequential
sub-tasks (ML Battleground 60m, Mercury2 30m, Crypto Predictor 60m, feedback
baseline + drift-monitor resets).

**Assessment:** Monthly retraining of three ML systems is real work; 43 min/mo is
negligible fleet cost. Only lever: move to self-hosted/`ACTIONS_RUNNER_LABEL`
(already supported via var) to zero hosted minutes. Do not reduce the training.

**Re-verify:** confirm ~40–60 min once per month, 0% fail.
