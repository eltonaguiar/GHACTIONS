# daily-picks-snapshot — SILENT-CONFIRMED
Repo: eltonaguiar/findtorontoevents_antigravity.ca | Corpus: 0 picks all stages, coe x3

## Recent runs
- SILENT_FAILURE scheduled: green runs but all report 0 picks across crypto/forex/stock — likely upstream API change or selector failure masked by success exit.

## YAML facts (local grep — .github/workflows/daily-picks-snapshot.yml exists)
- on: inferred daily schedule
- concurrency: group ${{ github.workflow }}-${{ github.ref }}
- timeout-minutes: 10
- coe x3 aligns with 3 runs with missing pick evidence.

## Signature / Classification: SILENT-CONFIRMED
- Apparent green with zero-pick output is a silent failure mode. Corpus already flags coe x3.
- No runtime errors in logs; classification driven by corpus pick-count anomaly.

## Draft hardening
- Add zero-row assert: assert picks count > 0 for at least one asset class per run; otherwise mark failed.
- No YAML change without repo access.
