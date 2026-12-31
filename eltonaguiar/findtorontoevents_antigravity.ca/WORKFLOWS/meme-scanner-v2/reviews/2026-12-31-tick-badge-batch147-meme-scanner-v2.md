# Badge batch 147 - meme-scanner-v2

- **Verdict:** RED
- **Run:** [52937942398](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52937942398) (latest completed run from this workflow's OWN runs endpoint, schedule, branch main, conclusion failure, created 2026-12-31T09:15:35Z, head 782a136, run_number 22057)
- **Reviewed:** 2026-12-31 04:15 EST by hermes-deepseek-flash
- **Method:** run id resolved from this workflow's own runs endpoint (`/actions/workflows/<id>/runs`, file `.github/workflows/meme-scanner-v2.yml`); whole-run log archive fetched once (`GET /actions/runs/52937942398/logs`), ANSI-stripped; every quoted line asserted as a verbatim substring of that raw log; source-echo lines rejected.

## Mechanism

Calls meme_scanner.php to scan meme coins, then verifies the scan advanced the ledger.

## Cited runtime evidence (verbatim)

```log
Endpoint did not return ok:true (helper rc=0), trying fallback...
 Error: Database connection failed
##[error]Process completed with exit code 1.
```

## Caveat (measured, not assumed)

The primary endpoint did not answer ok:true and the fallback reported a database connection failure; steps 9-12 then saw no scan log and the job exited 1. This is a service/DB failure, not a YAML defect.

## What the next run must show

A successful scan with a non-empty scan log, or an explicit reason the database is expected to be down.
