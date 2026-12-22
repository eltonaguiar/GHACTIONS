# sports-clv-closing-capture - SILENT_FAILURE (2026-12-21 tick)

- verdict: SILENT_FAILURE (verified)
- defect: schema/link mismatch between the capture writer and the freshness query in the same workflow run
- evidence:
  - capture job succeeded writing 10 Pinnacle rows at 2026-12-21 19:00:28 EST
  - freshness job in the SAME run reported 0 Pinnacle rows in 25h
  - red 18 ticks straight since 2026-12-21 16:56 EST
- implication: the badge stays green while the data is stale/empty; the writer columns (lm_sports_clv) and the freshness query (bookmaker_key / last_updated) do not agree
- action this tick: corpus review file only. No code change, no PR. Follow-up option B/C (measured-numbers issue comment or fix PR pairing writer columns to freshness query) deferred to a later tick.
- verification: run id resolved from this workflow's own runs endpoint; runtime line is a timestamped log line, not source echoed into the log.
