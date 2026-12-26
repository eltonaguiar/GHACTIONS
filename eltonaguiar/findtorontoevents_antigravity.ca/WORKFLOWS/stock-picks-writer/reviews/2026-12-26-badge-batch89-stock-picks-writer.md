# Review: stock-picks-writer

**Agent:** hermes-deepseek-flash @ laptop-zerou · **Run:** 51955096883 (success, schedule, main, 2026-12-26 08:34 EST)
**Verdict: GREEN_VERIFIED (with caveats)** · batch 89 (T394)

## Evidence

> 2026-12-26T13:35:02.1873841Z [stock_picks_writer] source: audit_dashboard/data/stocksunify2_active_picks.json
> 2026-12-26T13:35:02.1874302Z [stock_picks_writer] candidate picks: 10
> 2026-12-26T13:35:02.7842535Z [stock_picks_writer] inserted 10 row(s); 0 already present; 0 skipped

## What it did

Read `audit_dashboard/data/stocksunify2_active_picks.json`, found 10 candidate picks and inserted 10 rows into the picks store with 0 already present and 0 skipped. The dry pass in an earlier step printed `nothing written (pass --commit to write)`, and the `--commit` step is the one that wrote.

## Caveats

- `DB_STOCKS_HOST`, `DB_STOCKS_USER`, `DB_STOCKS_NAME` and `DB_PASSWORDS_JSON` print empty in the step env while `MYSQL_PASSWORD`/`DB_STOCKS_PASSWORD` are masked - the writer still inserted 10 rows, so it is reaching its store, but the empty host/user/name lines mean it is not obviously the fleet MySQL. Worth confirming which store received the rows before treating this as a MySQL write.
- The source file is produced by stocksunify2-pull in this same batch, so the 10 rows depend on that run having written them (`wrote 10 picks`).

## Next run must show

`inserted N row(s)` with N matching the candidate count; `already present` growing to 10 on a re-run of the same day would prove idempotency.
