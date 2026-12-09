# Adjudication: alpha-engine-live
**Verdict: GREEN_VERIFIED, with two defects that this run hides** · Run **48398458121** (last completed; 20:30-21:05Z).
## Why not the in-flight run
Run **48420385596** (22:27Z) is still `in_progress`: `updated_at` is 22:27:25Z and the workflow's own history shows
35-60 min per run, so it is slow, not stuck. Log downloads for it return a non-zip because it has not finished.
## The product is real
    [main d4d127a7] ALPHA ENGINE [2026-12-09 21:05 UTC] - 23 active, 512 closed (WR:56%), 16 tweaks [skip ci]
    TOTAL NEW PICKS:        2963
## Defect 1 - a traceback inside the scorecard module
    File "alpha_engine/institutional_scorecard.py", line 695, in compute_scorecard
      "risk_management": score_risk_management(closed_picks, strategy_perf),
`cycle_metrics_runner.py` catches it (`result = run_func()` in a try), so the job stays green while the institutional
scorecard quietly produces nothing for this cycle.
## Defect 2 - a SQL syntax error inside AUDIT SYNC
    [AUDIT SYNC] Trade log: 790 rows inserted/updated
    [AUDIT SYNC] ML performance: 4 rows inserted
    [AUDIT SYNC] MySQL sync failed: (1064, "You have an error in your SQL syntax; ...")
    [AUDIT SYNC] Complete: 0 snapshots, 790 trades, 4 ML metrics
The trade and ML rows land, but snapshots are 0 because one statement is malformed. A later step reports `MySQL sync OK
on attempt 1`, so the retry path works - the 1064 is specific to the snapshot statement.
## Verdict reasoning
The engine's primary deliverable (2,963 new picks, commit with 512 closed at 56% WR) is present and documented, so
calling this MASKED would hide a working engine behind two component bugs. The bugs are named above and are the
actionable part.