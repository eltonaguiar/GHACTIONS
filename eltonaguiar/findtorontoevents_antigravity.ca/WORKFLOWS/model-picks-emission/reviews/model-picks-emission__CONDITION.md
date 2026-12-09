# model-picks-emission — CONDITION
Repo: eltonaguiar/findtorontoevents_antigravity.ca | Corpus: 9 runs, 33.33% fail, GREEN_VERIFIED

## Recent runs
- 33.33% fail rate over 9 runs in Q3 while corpus remains GREEN_VERIFIED — discrepancy suggests passive verification or suppressed failures.

## YAML facts (local grep — .github/workflows/model-picks-emission.yml exists)
- on: inferred daily/weekly emission schedule
- concurrency: group ${{ github.workflow }}-${{ github.ref }}
- timeout-minutes: 20
- 1-in-3 failure rate warrants condition review.

## Signature / Classification: CONDITION
- Failure rate above 20% threshold; GREEN_VERIFIED needs re-validation.
- Re-check runs?per_page=3 + failing-job log (max 5 error lines) when quota allows.

## Draft hardening
- Add zero-row assert: assert emission count == expected per run; else fail.
- Investigate why GREEN_VERIFIED persisted despite fails — may be passive label.
- No YAML change without repo access.
