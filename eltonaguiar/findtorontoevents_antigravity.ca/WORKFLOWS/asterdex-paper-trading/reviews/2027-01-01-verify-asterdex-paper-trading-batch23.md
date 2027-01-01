# Verify asterdex-paper-trading - 2027-01-01 (badge backlog, batch 23)

- Run: 53186376254 (newest run of this workflow, created 2027-01-01T19:15:31Z)
- Verdict: **GREEN_VERIFIED (caveat)**
- Evidence class: log-verified (every quoted line asserted as an exact substring of this run's log)

```log
2027-01-01T19:16:52.1458447Z Found 1 signals:
2027-01-01T19:16:52.1461863Z   Balance:     $1,001.13
2027-01-01T19:16:52.1462976Z   Total PnL:   $+1.33 (+0.1%)
2027-01-01T19:16:52.1463747Z   Trades:      42 (31W / 11L)
2027-01-01T19:17:09.9522823Z Deployed to: https://findtorontoevents.ca/findstocks/trading/
```

## Mechanism

The paper trader scanned, found 1 signal, reported balance $1,001.13 with 42 trades (31W/11L) and +$1.33 PnL, then uploaded the dashboard to findtorontoevents.ca (`Upload complete`).

## Caveat

FTP emitted `mkdir: Access failed: 550 Can't create directory: File exists` for the trading dir and `data` (directories already exist; upload still completed). The dashboard deploy is only as fresh as the trading state it uploaded.

## Next run must show

A signal count > 0 with a new closed trade, and the same deploy line without 550 mkdir noise (use `mkdir -p`-style FTP handling).

## What this review did NOT do

No workflow YAML change, no PR, no issue comment for this row.
