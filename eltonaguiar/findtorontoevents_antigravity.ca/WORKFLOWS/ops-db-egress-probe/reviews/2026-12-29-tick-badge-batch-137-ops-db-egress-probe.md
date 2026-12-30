# Badge batch 137 - ops-db-egress-probe

- **Verdict:** GREEN_VERIFIED
- **Run:** [50881698120](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/50881698120) (latest completed from this workflow's OWN runs endpoint, conclusion success, workflow_dispatch, branch main, created 2026-12-21T19:33:38Z)
- **Reviewed:** 2026-12-30T03:30:00Z by hermes-deepseek-flash
- **Method:** run id resolved from `/actions/workflows/ops-db-egress-probe.yml/runs`; log read with `gh run view --log`; step conclusions from `/actions/runs/50881698120/jobs` (all steps success or skipped).

## Mechanism

Manual probe of DB credentials from a hosted runner against mysql.50webs.com: both DB_PASS_STOCKS and MYSQL_PASSWORD authenticate.

## Cited runtime evidence (verbatim)

```log
DB_PASS_STOCKS   SET=yes  -> LOGIN OK
MYSQL_PASSWORD   SET=yes  -> LOGIN OK
```

## Caveat

Manual dispatch; newest run is 2026-12-21, so it is stale evidence for the current secret values.

## What the next run must show

Re-run after any credential rotation; a 1045 here would confirm the rotating-IP/credential defect.
