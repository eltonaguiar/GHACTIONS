# ml-health-monitor — PROVISIONAL_GREEN

**Run:** 52914494749 (schedule, a8983b9f, 2026-12-31T06:16:09Z, conclusion `success`)
**Evidence:** whole-run log zip, ANSI-stripped, 372 lines (one job: `health-check`)
**Verdict:** PROVISIONAL_GREEN held — the monitor ran and printed a health report, but the report says 6 of 8 ML systems are OFFLINE, and the job stays green because it only reports.
**Cause:** `scripts/ml_system_health.py` prints `Summary: 2/8 systems healthy`; six systems show `[OFFLINE]` with `No models found` / `No picks file`, and Crypto ML Edge has a picks file with `0 active`. The workflow is a reporter, so the estate's unhealthy state is not a workflow failure — but it is not a green system either.
**Fix:** none yet.
**Re-verify:** the count must move above 2/8 or each OFFLINE system must be explained (retired vs broken). The Discord channel is unset (`DISCORD_ML_CHANNEL not set, printing to stdout`), so nobody is notified of this report.

## Log evidence (verbatim)

```
Summary: 2/8 systems healthy
⬛ ML Crypto Predictor [OFFLINE]
   Trained: No models found
   Picks:   Dec 31 1:16 EST (0m ago) (0 active)
✅ Mercury 2 [HEALTHY]
✅ Claude Gainer ML [HEALTHY]
```

## Side effects observed

- [x] report printed (concrete counts)
- [ ] artifact or commit
- [ ] notification (no Discord channel configured)

## Next run must show

`Summary: N/8 systems healthy` with N > 2, or per-system reasons that separate retired from broken.
