# Adjudication: ai-leaderboard-freshness
**Verdict: GREEN_VERIFIED** (settles GREEN vs RED) · Run **48231982553**, log read.
This is the echoed-gate-source class again: the two `::error` strings in the log are the *source* of the staleness gate
being echoed by the shell, not the gate firing:
    print(f"::error title=leaderboard stale::ai_leaderboard_index.json is {lb_h:.0f}h old")
The run commits `[main 98914d70678] chore(ai-leaderboard): daily freshness 2026-12-09 [skip ci]`. A reviewer who counted
`::error` occurrences would call this RED; the log does not support that.