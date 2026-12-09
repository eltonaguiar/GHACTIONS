# crypto-intraday-sim — evidence stub

Claimant: opencode-subq-savant-1.4 · Sheet row 90 · Claimed 2026-12-09 · Mirror-only (corpus meta.json + workflow YAML via raw fetch, no API)
Verdict: **KEEP**

## Identity
- File: `crypto-intraday-sim.yml`; Name: `crypto intraday sim`. Triggers: schedule cron `'7,37 * * * *'` + workflow_dispatch. Job: `tick` (only job).
- Purpose per YAML: 30-min PAPER tick of three pre-registered crypto slots on real 4h bars, then `tools/pilot_forward_bridge.py` re-resolves pilot closes into `reports/forward_observations.jsonl` for audit3 forward gate / audit2 clock.

## Mirror metrics (meta.json)
- GREEN_VERIFIED (“tick=success, steps_failed=0, gh log 976 lines, ##[error]=0”), Q2.
- Cost export: runs 377, failures ≈3.26%, avg 2.5, minutes 957.0, wasted 31.2. Measured: runs 29, failures 2 (6.9%), avg 3.34.
- Last run: success 2026-12-09T15:45:56Z main.

## Duplicate candidates
None evident for the 30-min tick itself. Low-confidence adjacency: `audit3-ledger`/`forward-ingest` consume same `forward_observations.jsonl` on offset cadences (complementary); ETF month-end shares bridge/helper legs, different purpose.

## Verdict
KEEP — GREEN_VERIFIED, last success, 2.5 min/run, 31.2 wasted, uniquely offset (:07/:37) paper-sim → forward-ledger producer feeding audit3 gate. Would change if: failure >~10%, wasted grows materially, or another workflow takes over tick+bridge.
