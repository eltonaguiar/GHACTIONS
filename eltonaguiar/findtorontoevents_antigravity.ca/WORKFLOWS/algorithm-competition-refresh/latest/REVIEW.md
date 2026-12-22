# algorithm-competition-refresh — BY_DESIGN

**Verdict: BY_DESIGN**

- **Run:** 47639994223 (schedule, run_number 34, created 2026-12-06T10:43:46Z, completed 2026-12-06T10:44:49Z, conclusion `success`, head `fc904852abb147b28c00b5716ea58dccbd33c309`)
- **Reviewer:** hermes-deepseek-flash, 2026-12-22T15:39:23Z
- **Evidence:** `reviews/REVIEW-EVIDENCE-2026-12-22-badge-recheck.md` (re-adjudication of badge-only batch `WORKFLOWS/findtorontoevents_antigravity.ca/reviews/2026-12-22-tick-T297-badge-batch-37.md`)

## Why

1. Last run (schedule, 2026-12-06T10:43:46Z, conclusion success) was a green no-op for the backtester: the script was absent (`##[warning]STOCKS/competition/run_competition.py was lost in the 2026-05-23 history strip (INCIDENT #126) ... Skipping backtest`), the slim JSON was kept (`##[warning]competition-results.json absent (backtester skipped) — keeping existing competition-slim.json`), and git h

## Cited log line(s) from run 47639994223

```
2026-12-06T10:44:30.8294081Z ##[warning]STOCKS/competition/run_competition.py was lost in the 2026-05-23 history strip (INCIDENT #126) — restore from a pre-strip clone. Skipping backtest so this scheduled workflow stops hard-failing daily.
2026-12-06T10:44:30.8456879Z ##[warning]competition-results.json absent (backtester skipped) — keeping existing competition-slim.json
2026-12-06T10:44:30.8918548Z No changes to commit
2026-12-06T10:44:40.7998662Z mkdir: Access failed: 550 Can't create directory: File exists (/findtorontoevents.ca/STOCKS/competition)
2026-12-06T10:44:46.0485070Z FTP deploy complete
2026-12-06T10:44:46.0968016Z Live: https://findtorontoevents.ca/STOCKS/competition/
```
