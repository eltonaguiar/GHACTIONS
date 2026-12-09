# Adjudication: daily-miracle-scan
**Verdict: GREEN_VERIFIED** - this CORRECTS an earlier SILENT_FAILURE (run 48183150280) · Run **48427104425** (success), log read.
    {"ok":true,"elapsed":"11.15s","steps":["Schema: OK","Resolve: W:0 L:0 E:0 pending:0",
     "Learning: 8 strategy adjustments made","Scanner: scanned=66 signals=0 saved=0 time=10.52s",
     "Dashboard: total=249 today=0 win_rate=5.65% PF=0.1826"]}
Every one of the five stages reports OK and the scanner did real work: 66 symbols scanned, 0 signals, 0 saved. Zero new
signals is an honest zero, not a skip. The earlier run's all-FAILED response is now covered by a gate that exits 1
(`|| { echo "::error::Daily scan failed, had FAILED steps, or response was unparseable"; exit 1; }`).
Residual (not a verdict blocker): the wrapper prints `New picks: N/A` because the API returns no `picks` key - the count
lives inside `steps` as `signals=0`. Worth surfacing as a number so the log line is self-explanatory.