# Badge batch 143 - db-backup-email

- **Verdict:** GREEN_VERIFIED (caveated)
- **Run:** [52451605728](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52451605728) (latest completed success from this workflow's OWN runs endpoint, branch main, created 2026-12-29T04:49:19Z = 2026-12-28 23:49:19 EST)
- **Reviewed:** 2026-12-30T06:48:00Z by hermes-deepseek-flash
- **Method:** run id resolved from this workflow's OWN runs endpoint (`actions/workflows/282205662/runs?branch=main`); log zip pulled with `gh api repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52451605728/logs`; every quoted line below asserted programmatically as a verbatim substring of the raw runtime log (source-echo lines rejected).

## Mechanism

Two jobs on self-hosted gx10 runners: dump `ejaguiar1_backtests` (17 small tables + sharded `bt_backtest_trades`) and `ejaguiar1_stocks.at_local_picks` (sharded 2M rows), then upload each dump and its manifest as a workflow artifact.

## Cited runtime evidence (verbatim, timestamped)

```log
2026-12-29T06:38:30.5529073Z Artifact db-backup-backtests-bt_backtest_trades-52451605728 has been successfully uploaded! Final size is 3210171814 bytes. Artifact ID is 18120034852
2026-12-29T06:57:58.6058764Z Artifact db-backup-stocks-at_local_picks-52451605728 has been successfully uploaded! Final size is 1341509747 bytes. Artifact ID is 18122922043
2026-12-29T06:48:17.7436008Z ##[warning]InterfaceError: 2013: Lost connection to MySQL server during query - reconnecting (1/3) and resuming at shard 1
```

## Caveat

Both dumps are real and uploaded (3,210,171,814 B backtests artifact + manifest 18120743163; 1,341,509,747 B at_local_picks artifact + manifest 18123565190). The at_local_picks dump hit MySQL connection drops (`InterfaceError: 2013`, then `OperationalError: 1158 ... Got an error reading communication packets`) and the dumper reconnected and resumed from shard 1 - so the artifact exists but was produced across reconnects; shard integrity is worth a restore proof, not assumed from the badge.

## What the next run must show

Both artifact-finalized lines with a fresh run id, and ideally the restore-proof line from the dump tool showing the archive restores into a throwaway server.
