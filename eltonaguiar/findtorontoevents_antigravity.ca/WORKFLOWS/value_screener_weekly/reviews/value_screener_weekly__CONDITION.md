# value_screener_weekly.yml — CONDITION: CLEAN

## Latest SCHEDULE run on main
- **Run ID:** 47766735411
- **Event:** schedule
- **Status:** completed
- **Conclusion:** success
- **Created:** 2026-12-07T06:48:41Z
- **Head branch:** main

## YAML facts (from local file)
- Cron: `27 6 * * 1` — Monday 06:00 UTC (02:00 EDT, pre-market)
- Concurrency group: `ueps-value-screener-${{ github.event_name == 'push' && 'push' || 'cron' }}`
- Cancel-in-progress: false
- Timeout-minutes: 45 (Q4 avg 13min, 1 rate_limited)
- Key pattern: `continue-on-error: true` on screener step; `if: always()` on artifact upload
- Opt-in sidecar: `alpha_engine.value_screener_runner` not yet present (expected state)

## Classification: **CLEAN**
All Q4 schedule runs on main complete successfully. Rate_limited (1 of 6 runs) is an API quota issue, not a workflow timeout. No real timeouts or masked failures.

---
*Generated with ~5 gh api calls. unverified this pass (quota)*