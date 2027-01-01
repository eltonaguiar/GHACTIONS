# Verify asterdex-paper-trading - 2027-01-01 (badge backlog, batch 21)

- Run: 53087508395 (newest run of this workflow, schedule, main)
- Verdict: **GREEN_VERIFIED**
- Evidence class: log-verified (every quoted line asserted as an exact substring of this run's log)

```log
2027-01-01T04:20:04.2011052Z   Balance:     $1,001.13
2027-01-01T04:20:04.2148774Z [Klines] 10/10 symbols fetched via https://data-api.binance.vision
2027-01-01T04:20:04.8036223Z [main e531f1f1] AsterDEX paper trade: 2027-01-01T04:20:04Z [skip ci]
2027-01-01T04:20:23.1640715Z Pushed successfully on attempt 2
2027-01-01T04:20:33.6909750Z mkdir: Access failed: 550 Can't create directory: File exists (/findtorontoevents.ca/findstocks/trading)
2027-01-01T04:20:34.6566828Z Upload complete
2027-01-01T04:20:34.7085813Z Deployed to: https://findtorontoevents.ca/findstocks/trading/
```

## Mechanism

strategy_runner scanned in paper mode (balance $1,001.13, 15 open positions, 10/10 klines fetched), dashboard data was generated, commit e531f1f1 was pushed on attempt 2, and the FTP deploy uploaded (Upload complete, Deployed to the trading URL).

## Caveat

First push attempt was rejected and retried successfully; FTP `mkdir` returned 550 'File exists' for already-existing directories (benign - the upload completed).

## Next run must show

A push on attempt 1 and the same FTP deploy confirmation, or a real FTP error.

## What this review did NOT do

No workflow YAML change, no PR, no issue comment for this row.
