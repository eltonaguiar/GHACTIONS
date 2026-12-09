# quan-engine-live — evidence stub

Claimant: opencode-subq-savant-1.4 · Sheet row 337 · Claimed 2026-12-09 · Mirror-only (corpus meta.json + workflow YAML via raw fetch, no API)
Verdict: **KEEP**

## Identity
- File: `quan-engine-live.yml`; Name: `QUAN ENGINE - Live Autonomous Scanner`
- Triggers: `schedule: cron '43,13 * * * *'` (twice hourly :13/:43) + `workflow_dispatch` (mode: full-cycle|scan-only)
- Job: `quan-engine` (25-min timeout, `cancel-in-progress: false`). Producer: `quan_engine.scanner` → `quan_engine/audit_push.py` → `alpha_engine/outcome_resolver.py`; commits `quan_engine/data/*.json`, verifies MySQL persistence.

## Mirror metrics (meta.json)
- GREEN_VERIFIED, runtime_verified, Q2; verdict_note: “parallel review: 5/5 success runs; evidence REVIEW.md”.
- Cost export: runs 384, minutes 1182.0, avg 3.1, failure_pct 8.0, wasted 94.6. Measured: runs 28, failures 1 (3.57%), avg 3.16.
- Last run: id 48340838858 success 2026-12-09T15:50:20Z main.

## Duplicate candidates
None evident from name+cron+meta (low confidence; corpus-wide cron scan not done under mirror-only constraint). Producer specific to this workflow.

## Verdict
KEEP — 5/5 parallel-review successes, last success, 3.1 min/run, no evident duplicate. Would change if: failure/wasted climb materially, or corpus scan shows another slug running same `quan_engine.scanner` producer.

## Critic addendum — 2026-12-09
Critic addendum 2026-12-09 (false-success risk): Push picks to audit trail and Resolve TP/SL outcomes both continue-on-error:true — DB write/resolution failures invisible in conclusion. Verdict stays KEEP with flag; recommend fail-loud on those steps.
