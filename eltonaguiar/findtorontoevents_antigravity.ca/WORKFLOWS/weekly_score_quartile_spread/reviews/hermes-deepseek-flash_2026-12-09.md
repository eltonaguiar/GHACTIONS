# Review: weekly_score_quartile_spread
**Verdict: GREEN_VERIFIED with a broken dependency path** · Run id **47846940429** (schedule, weekly Mon 14:49, 1.1 min)
## Product vs defect in the same run
- Product: `wrote .../tools/data/score_pnl_analysis.json` - the quartile analysis was produced.
- Defect: `cot_lag_corrector: DB fetch returned no rows. err=DB connection failed: pymysql not installed. Run: pip i...`
  A component of the run cannot reach the DB because **pymysql is not installed** in that job, and it reports it as
  "no rows" in a warning rather than failing.
## Dimension checks
- **Performance**: 1.1 min, attempt 1.
- **Caching**: none; installs `numpy pymysql` at workflow level, so the missing module is a per-job environment gap, not a
  missing pin.
- **Skipped runs**: 4 schedule runs, all success (weekly cadence).
## Recommendation
Install `pymysql` in the job that runs `cot_lag_corrector`, or fail when the corrector cannot read the DB - "no rows" and
"no driver" are different facts.
