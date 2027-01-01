# Verify backtest-and-deploy - 2027-01-01 (badge backlog, batch 23)

- Run: 53184157393 (newest run of this workflow, created 2027-01-01T18:57:24Z)
- Verdict: **GREEN_VERIFIED (caveat)**
- Evidence class: log-verified (every quoted line asserted as an exact substring of this run's log)

```log
2027-01-01T18:59:26.7356385Z HTTP Error 404: {"quoteSummary":{"result":null,"error":{"code":"Not Found","description":"No fundamentals data found for symbol: SQ"}}}
2027-01-01T19:01:03.7981405Z   [SCOUT  ] Crypto RSI Scout               $326697.20 (+3166.97%)  2 picks
2027-01-01T19:01:05.1675964Z [main 5c8e0d9c] data: Auto-update backtest results 2027-01-01 19:01 UTC [skip ci]
2027-01-01T19:01:57.5544477Z   Uploaded: riseoftheclaw/data/backtest_v2_output.txt
```

## Mechanism

The backtest ran the strategy suite, printed a Summary table, committed the results (`5c8e0d9c`) and FTP-uploaded the backtest/dashboard data files (backtest.js, backtest_v2_output.txt, consistency/battle-test JSON).

## Caveat

The Summary contains implausible equity values for a paper backtest (e.g. `Crypto RSI Scout $326697.20 (+3166.97%)`, `Quality Minus Junk $264594.76 (+2545.95%)`, alongside `$84.21 (-99.16%)`), and a fundamentals lookup for `SQ` returned HTTP 404. Most strategies show 0 picks, so the table is dominated by compounding artefacts rather than tradable results.

## Next run must show

A summary whose equity figures stay within a plausible band (or are labelled as unbounded compounding), and no 404 for a symbol that is still in the universe.

## What this review did NOT do

No workflow YAML change, no PR, no issue comment for this row.
