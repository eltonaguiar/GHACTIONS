# torontoevent-goldmine-tracker — CONDITION-HARDEN
Repo: eltonaguiar/findtorontoevents_antigravity.ca | Corpus: 24 runs timeout:4

## Recent runs
- RECHECK prior HARDEN-provisional: YAML timeout5 + cancel-in-progress:true vs 4 timeouts/24 runs.
- Draft was 15m/false pending log. Confirm from latest schedule log.

## YAML facts (local grep — .github/workflows/torontoevent-goldmine-tracker.yml exists)
- cron: '15 7 * * *', '15 18 * * *', '15 0 * * *' — 3x daily
- concurrency: group ${{ github.workflow }}-${{ github.ref }}, cancel-in-progress: true
- timeout-minutes: 5 — very tight for checkout+track+commit job
- No cache / continue-on-error hits

## Signature / Classification: CONDITION-HARDEN
- Corpus timeout:4/24 aligns with 5-min ceiling on local YAML; cancel-in-progress:true can cancel running instance when next cron fires.
- Run-level confirmation pending (quota), so provisional HARDEN stands.

## Draft hardening
- timeout-minutes: 5 -> 15
- concurrency cancel-in-progress: true -> false (queue instead of cancel)
- Optionally continue-on-error on non-critical steps only if log shows one step blocking commit.
- Apply changes only after log re-check confirms timeouts.
