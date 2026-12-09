# daily-miracle-scan — SILENT-CONFIRMED
Repo: eltonaguiar/findtorontoevents_antigravity.ca | Corpus: green runs but API body all stages FAILED (Schema/Resolve/Learning/Scan), coe x2

## Recent runs
- SILENT_FAILURE scheduled: workflow exits green but API body shows all four stages FAILED — likely swallowed exception or continue-on-error masking step failures.

## YAML facts (local grep — .github/workflows/daily-miracle-scan.yml exists)
- on: inferred daily schedule
- concurrency: group ${{ github.workflow }}-${{ github.ref }}
- timeout-minutes: 20
- coe x2 indicates 2 of some runs had incomplete evidence.
- continue-on-error: true likely permits green exit despite stage failures.

## Signature / Classification: SILENT-CONFIRMED
- Green runs with all-stage API failures = silent failure. Corpus coe x2 supports.
- Treat as silent set; no confirmed log lines available offline.

## Draft hardening
- Replace continue-on-error: true with step-level isolates; assert each stage returns non-empty/non-error body.
- Add fail-fast if Schema/Resolve/Learning/Scan all return FAILED in API body.
- No YAML change without repo access.
