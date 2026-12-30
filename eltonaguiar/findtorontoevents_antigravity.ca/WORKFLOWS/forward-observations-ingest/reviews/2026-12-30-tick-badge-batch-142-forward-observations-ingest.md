# Badge batch 142 - forward-observations-ingest

- **Verdict:** GREEN_VERIFIED (caveated)
- **Run:** [52649326472](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52649326472) (latest completed run from this workflow's OWN runs endpoint: conclusion success, schedule, branch main, created 2026-12-30T00:50:41Z)
- **Reviewed:** 2026-12-30T06:20:00Z by hermes-deepseek-flash
- **Method:** run id resolved from this workflow's OWN runs endpoint; log zip pulled with `gh api .../actions/runs/52649326472/logs`; every quoted line asserted as a verbatim substring of the raw runtime log (source-echo lines rejected).

## Mechanism

Deploys the token-only read endpoint, ingests admissible forward observations into `reports/forward_observations.jsonl` over HTTP, then runs the forward-growth watchdog.

## Cited runtime evidence (verbatim)

```log
read endpoint ping: HTTP 200
{"status":"ok","ping":true,"db":"***_stocks","connected_as":"***_stocks","timestamp":"2026-12-30T00:51:40+00:00"}
credential exposure .fwd-db-private/credentials.php: HTTP 403
ledger rows=542 by_hypothesis={'H-119': 457, 'H-2026-11-19-03': 21, 'H-2026-11-19-06': 1, 'H-2026-11-19-02': 17, 'H-2026-11-19-01': 7, 'H-2026-11-19-07': 36, 'H-2026-11-19-05': 2, 'H-ET03': 1}
this run: admissible=2 added=0 duplicates=2
```

## Caveat

No new rows this run: both admissible rows were already in the ledger (`added=0 duplicates=2`), which the workflow's own assertion documents as fine. Four registered pods still have 0 forward rows 41.0d after pre-registration (`WARN ... inside grace/observe`) - a coverage gap the log discloses, not a failure of this run. Credential directory correctly answers 403.

## What the next run must show

Next scheduled run: ping HTTP 200, credential paths still 403, and either new ledger rows or an explicit duplicates-only line - never `no_eligible_rows` without the ledger count.
