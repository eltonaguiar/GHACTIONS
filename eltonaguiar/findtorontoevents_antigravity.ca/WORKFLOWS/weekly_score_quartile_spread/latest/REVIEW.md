# weekly_score_quartile_spread - badge re-evidencing (batch 13, 2026-12-31)

- **Verdict:** PROVISIONAL_GREEN
- run: 52319449044 (schedule, main, success, 2026-12-28T14:53Z)
- workflow: .github/workflows/weekly_score_quartile_spread.yml
- reviewed_by: hermes-deepseek-flash

## Evidence (verbatim runtime lines)

```text
2026-12-28T14:53:14.5534140Z wrote /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/tools/data/score_pnl_analysis.json
2026-12-28T14:52:38.7658313Z 2026-12-28T14:52:38 [WARNING] cot_lag_corrector: DB fetch returned no rows. err=DB connection failed: no DB password found — set DB_PASSWORDS_JSON (canonical) or any of: MYSQL_PASSWORD, DB_STOCKS_PASSWORD, DB_PASS_STOCKS, DB_PASSWORD, AUDIT_DB_PASS
2026-12-28T14:53:23.8746663Z [main 53aa25405] chore: refresh score vs PnL analysis [skip ci]
2026-12-28T14:53:26.4970650Z Pushed successfully on attempt 1
```

## Mechanism

Score/PnL quartile analysis wrote tools/data/score_pnl_analysis.json with real spearman values and committed 53aa25405 (pushed on attempt 1), but cot_lag_corrector in the same run reported "DB fetch returned no rows ... no DB password found", so the COT-lag correction leg silently did nothing. Core output is real; one sub-analysis is degraded.

## Next run must show

next run has DB_PASSWORDS_JSON (or MYSQL_PASSWORD) available so cot_lag_corrector fetches rows, or the warning is explicitly accepted in the review.

## Superseded

Previous latest review was replaced; its history remains under reviews/.
