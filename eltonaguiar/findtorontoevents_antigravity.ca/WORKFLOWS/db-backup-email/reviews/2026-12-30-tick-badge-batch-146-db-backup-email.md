# Badge batch 146 - db-backup-email

- **Verdict:** GREEN_VERIFIED
- **Run:** [52680296062](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52680296062) (latest completed success from this workflow's OWN runs endpoint, branch main)
- **Reviewed:** 2026-12-30 by hermes-deepseek-flash (batch 146)
- **Method:** run id resolved from this workflow's own `runs?branch=main&per_page=1` endpoint; log zip pulled with `gh api repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52680296062/logs`; every quoted line below is asserted programmatically as a verbatim substring of the raw runtime log (source echoes rejected).

## Mechanism

Dumps the 50webs MySQL DB in 2M-row shards on the self-hosted gx10 runner, proves the dump restorable in a scratch MySQL, uploads shards+manifest as artifacts.

## Cited runtime evidence (verbatim, timestamped)

```log
2026-12-30T07:42:37.1472829Z COUNTS OK: all 250278116 dumped rows reconcile with the source
2026-12-30T07:42:37.1471521Z RESTORE OK: ejaguiar1_stocks.at_local_picks first shard — 2000000 rows match the shard's manifest count
2026-12-30T07:43:41.0577963Z Artifact db-backup-stocks-at_local_picks-52680296062 has been successfully uploaded! Final size is 1362326204 bytes. Artifact ID is 18222160517
```

## Caveat

None material: dump, restore proof and row reconciliation all agree.

## What the next run must show

Same `COUNTS OK` reconciliation on the next scheduled run.
