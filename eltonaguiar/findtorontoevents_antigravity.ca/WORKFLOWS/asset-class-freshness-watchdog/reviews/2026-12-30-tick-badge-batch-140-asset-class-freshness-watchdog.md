# Badge batch 140 - asset-class-freshness-watchdog

- **Verdict:** GREEN_VERIFIED
- **Run:** [52529258709](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52529258709) (latest completed run from this workflow's OWN runs endpoint: conclusion success, schedule, branch main, created 2026-12-29T13:19:35Z)
- **Reviewed:** 2026-12-30T05:10:00Z by hermes-deepseek-flash
- **Method:** run id resolved from this workflow's OWN runs endpoint; log read with `gh run view --log`; every quoted line asserted as a verbatim substring of the raw log (source-echo lines rejected).

## Mechanism

Fetches the production dashboard payload, generates the per-asset-class freshness report and uploads it as an artifact.

## Cited runtime evidence (verbatim)

```log
-rw-r--r-- 1 runner runner 22244914 Dec 29 13:20 audit_dashboard/data/dashboard_data.json
Wrote: /tmp/asset_class_freshness.json
Artifact asset-class-freshness-report has been successfully uploaded! Final size is 1611 bytes. Artifact ID is 18147503596
```

## Caveat

The generator runs with `--warn-only`, so stale classes can never fail this job; the 1,611-byte artifact is the sole product and it has no reader in the repo (upload-only).

## What the next run must show

A consumer for the artifact, or a non-warn-only mode once the report is trusted.
