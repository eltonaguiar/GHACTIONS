# audit3-ledger — GREEN_VERIFIED

**Verdict: GREEN_VERIFIED**

**Run:** 49188354861 (schedule, 2026-12-14T00:56:51Z, attempt 1)
**Reviewer:** hermes-deepseek-flash, 2026-12-14T02:50Z

## Cited log lines

```
2026-12-14T00:57:24.5653731Z canonical view: audit.canonical.v1 rows: 9744 sha: 5af859c760eb
2026-12-14T00:58:25.6278830Z [APPLY] wrote 30 rows across 15 pairs.
2026-12-14T00:58:37.3400580Z wrote /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/audit_dashboard/data/audit2_pods.json: 12 pods
2026-12-14T00:58:37.3874423Z wrote /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/audit_dashboard/data/audit2_forward.json: rows=491 hypotheses=9 orphans=[] pods_without_rows=4
```

## What this establishes

The ledger rebuilt from a 9744-row canonical view (audit.canonical.v1, sha 5af859c760eb), applied 30 fresh FX bars across 15 pairs, and wrote both downstream artifacts — audit2_pods.json (12 pods) and audit2_forward.json (rows=491, hypotheses=9, orphans=[]).

## Caveat

'pods_without_rows=4' — four registered pods contributed nothing to the forward file this cycle. The run also carries deliberate `|| { echo '::error ...'; exit 0; }` backfill guards, so a vendor-install or gate failure surfaces as an annotation, not a red job.

## Method

Run id resolved from this workflow's own runs endpoint (`branch=main`) — never reused from a neighbouring workflow. Every cited line above was extracted verbatim from that run's own log and re-checked as an exact substring of it; executor echoes (`[command]`, step `with:` blocks, YAML bodies) were excluded, so no line here is source code printed into the log.
