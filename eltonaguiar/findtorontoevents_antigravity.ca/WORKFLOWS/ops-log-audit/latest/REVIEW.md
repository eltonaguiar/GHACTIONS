# Badge batch 145 - ops-log-audit

- **Verdict:** GREEN_VERIFIED
- **Run:** [52924975254](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52924975254) (latest completed run from this workflow's OWN runs endpoint, conclusion success, event schedule, branch main, created 2026-12-31T07:38:45Z (2026-12-31 02:38:45 EST), head 937798a7, attempt 1)
- **Reviewed:** 2026-12-31 03:20 EST by hermes-deepseek-flash
- **Method:** run id resolved from the workflow's own runs endpoint (`/actions/workflows/431362238/runs`, workflow file `.github/workflows/ops-log-audit.yml`); whole-run log archive fetched once (`GET /actions/runs/52924975254/logs`), ANSI-stripped; every quoted line asserted as a verbatim substring of that raw log; source-echo lines rejected.

## Mechanism

Three-arm matrix (shard 0..2 of 3): each arm pages the GitHub Actions runs feed in strided pages (10 pages, one API call per page), prints a FAIL line per failing workflow, and uploads `audit_shard_N.json` as an artifact.

## Cited runtime evidence (verbatim)

```log
runner=runnervmee2he shard=0/3 mode=runs-feed
shard 0: pages=10 calls=10 workflows_seen=204 failing=25
shard 1: pages=10 calls=10 workflows_seen=200 failing=26
shard 2: pages=10 calls=10 workflows_seen=200 failing=30
Artifact audit-shard-1 successfully finalized. Artifact ID 18313790047
```

## Caveat (measured, not assumed)

The 81 FAIL lines (25+26+30) are the audit's findings, not its own failure; they are a runs-feed snapshot and were not individually re-verified here. The audit is read-only (runs feed + artifact upload).

## What the next run must show

All three shards complete and upload their artifacts, with failing counts staying comparable - a jump would mean new breakage somewhere in the fleet.
