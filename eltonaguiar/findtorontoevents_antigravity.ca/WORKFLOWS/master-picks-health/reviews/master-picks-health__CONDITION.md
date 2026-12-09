# master-picks-health — SILENT (corrected)

**Final classification: SILENT** (was CONDITION in prior stub internal classification — changed; corpus verdict SILENT_FAILURE; mechanism unverified, see below)

## Corrected YAML facts (49 lines) — previously "not yet grepped"
- Cron `'54 */4 * * *'` (every 4h at :54; comment L5 says "minute 30" — comment/code drift) + workflow_dispatch
- Concurrency workflow-ref group, `cancel-in-progress: true`; permissions `contents: read`; **timeout-minutes: 5** (tightest in batch); runs-on vars-label||ubuntu-latest; setup-python@v6, no cache, no coe
- Steps: checkout, setup-python, `pip install requests` (only dep), `python signal_aggregator/send_health_score.py` with `DISCORD_MASTER_PICKS` secret (L39–43), then `Log result, if: always()` unconditionally echoes `Health score update completed at ...` (L45–48) — prints "completed" even when the send step failed (job still goes red absent coe, but log line misleads)

## Evidence
- CSV: Q4, CLEAN_IN_WINDOW, **51 runs, 0.0% failure**, avg 1.0 min, verdict `SILENT_FAILURE`, note empty.
- Parent brief labels this SILENT but gives no mechanism; no masking construct exists in YAML (no coe, no `|| true`) — silent mechanism, if any, is script-internal (`signal_aggregator/send_health_score.py` absent from snapshot; Discord send result unasserted). **Unverified this pass** (GitHub 403 probe 10:22Z, reset 10:44Z). Do not over-claim: SILENT rests on corpus verdict + prior labelling, not on rechecked logs.

## Draft fix (zero-row asserts, silent set)
1. Script/workflow assert: health payload rows > 0 AND Discord POST returns 2xx with message id — else `::error` + exit 1 (zero-row/zero-send = red job).
2. Make `Log result` conditional on send outcome (`if: steps.send.outcome == 'success'`), echo failure+outcome otherwise.
3. Re-check after quota reset: latest schedule log grep for send errors / empty-payload branches; raise timeout 5→10 min if payload build grows.
