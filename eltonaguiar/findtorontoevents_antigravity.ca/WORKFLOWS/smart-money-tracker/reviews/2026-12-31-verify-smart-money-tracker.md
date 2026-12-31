# smart-money-tracker — SILENT_FAILURE

**Run:** 52739666362 (schedule, c2e25a9c, 2026-12-30T11:22:55Z, conclusion `success`)
**Evidence:** whole-run log zip, ANSI-stripped, 882 lines (jobs: schedule-fields/resolve, finnhub-data, social-sentiment, consensus)
**Verdict:** SILENT_FAILURE — the run is green while its own output is empty and malformed: every consensus score is `0/100`, the Challenger produced 0 signals, the showdown prints `1/0/?`, sentiment and target rows are 0, and the overview summary printed nothing.
**Cause:** the previous review of run 51777123378 (2026-12-25) already required "non-zero consensus scores and a showdown payload with total_algos > 0; if they stay zero, the step should fail instead of printing a rank of 1/0/?". The same lines reappear on 2026-12-30, so the defect is persistent across five days. The showdown guard exits 1 only when `rank is None`; a rank of 1 with `total_algos` missing/0 passes, so a null payload is reported as success. The summary block after `=== SMART MONEY INTELLIGENCE SUMMARY ===` is empty (no top consensus, no challenger line).
**Fix:** none yet. Suggested: parse both payload shapes and `sys.exit(1)` when `total_algos` is falsy or every score is 0; un-skip the verify path.
**Re-verify:** the next run must print a nonzero top score, `total_algos > 0`, `Challenger win rate` from a real payload, and a non-empty overview summary.

## Log evidence (verbatim)

```
  Scores calculated: 12
    NFLX     0/100    (MODERATE)
  Challenger signals: 0
  Challenger rank: 1/0/?
  Challenger win rate: 0%
  Sentiment rows: 0
  Targets fetched: 0
Reddit credentials not set  skipping WSB sentiment (set REDDIT_CLIENT_ID and REDDIT_CLIENT_SECRET in GitHub Secrets)
=== SMART MONEY INTELLIGENCE SUMMARY ===
```

`Scores calculated: 12` shows the API answered `ok`, so this is not a transport failure — it is an all-zero result accepted as success. `1/0/?` is a rank out of zero algorithms (`?` is the win-rate default).

## Side effects observed

- [x] analyst ratings stored (48 fetched, AAPL verify shows 12 rating periods, target_mean $293.07)
- [ ] target prices (0 fetched)
- [ ] insider sentiment rows (0)
- [ ] challenger signals (0)
- [ ] social sentiment (skipped: no Reddit credentials)
- [x] no failure surfaced anywhere in the run (the defect)

## Next run must show

A showdown line with a real denominator (`rank/N`, N > 0) and at least one nonzero consensus score; otherwise the step must be red.
