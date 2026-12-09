# gha-health-audit — SILENT (reporting anomaly)
Repo: eltonaguiar/findtorontoevents_antigravity.ca | Corpus: 52r, GREEN_VERIFIED, 20% fail (Q3)

## Recent runs
- Sweep CLEAN? corpus notes GREEN_VERIFIED but 20% fail rate in Q3 — treat as failing-rate review rather than clean pass.

## YAML facts (local grep — .github/workflows/gha-health-audit.yml exists)
- on: inferred from schedule context
- concurrency: group ${{ github.workflow }}-${{ github.ref }}
- timeout-minutes: 20
- 20% fail suggests intermittent job failures or flaky assertions.

## Signature / Classification: SILENT (reporting anomaly)
- GREEN_VERIFIED label conflicts with 20% failure rate. Flag for manual review.
- No local log lines; classification driven by corpus rate mismatch.

## Draft hardening
- If 20% fail persists: add retry with exponential backoff on flaky steps; set fail-fast on critical health check.
- No YAML change without repo access.
