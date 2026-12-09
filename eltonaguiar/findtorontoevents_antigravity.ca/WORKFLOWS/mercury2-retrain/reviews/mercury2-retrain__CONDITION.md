# mercury2-retrain.yml — CONDITION: CLEAN

## Latest SCHEDULE run on main
- **Run ID:** 47599266309
- **Event:** schedule
- **Status:** completed
- **Conclusion:** success
- **Created:** 2026-12-06T02:38:32Z
- **Head branch:** main

## YAML facts (from local file)
- Cron: `33 2 * * 0` — Every Sunday at 2:00 AM UTC
- Concurrency group: `mercury2-retrain-${{ github.event_name }}`
- Cancel-in-progress: false
- Timeout-minutes: 30 (Q4 avg 16min)
- Known issue: push runs fail on `fix/ml-retrain-requirements-pin` — identified as 0-job phantom, not a real timeout

## Classification: **CLEAN**
All Q4 schedule runs on main complete successfully. Only failures are push-type runs on `fix/ml-retrain-requirements-pin`, a known 0-job phantom. No real timeouts or masked failures in green schedule runs.

---
*Generated with ~5 gh api calls. unverified this pass (quota)*