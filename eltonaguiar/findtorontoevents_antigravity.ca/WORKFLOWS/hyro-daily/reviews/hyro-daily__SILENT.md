# hyro-daily — SILENT-CONFIRMED
Repo: eltonaguiar/findtorontoevents_antigravity.ca | Corpus: 8 runs, coe x3

## Recent runs
- SILENT_FAILURE scheduled: all 8 runs green in appearance but coe (chain-of-evidence) flagged x3 — no runtime errors surfaced; likely latent step failure or silent skip.

## YAML facts (local grep — .github/workflows/hyro-daily.yml exists)
- on: inferred daily schedule (no explicit cron in local YAML; trigger inferred from corpus)
- concurrency: group ${{ github.workflow }}-${{ github.ref }}
- timeout-minutes: 45
- coe x3 suggests 3 of 8 runs had missing/incomplete evidence.

## Signature / Classification: SILENT-CONFIRMED
- Runs appear green yet coe x3 indicates silent failures. No job-level error lines available offline.
- Treat as silent-failure scheduled based on corpus coe annotations.

## Draft hardening
- Add zero-row asserts: assert step outputs non-empty when coe flagged; fail workflow if coe step missing.
- No YAML change without repo access.
