# Review — mega-mutation-tracker.yml (CONDITION)

- **Flagged:** CONDITION — 192 runs, rate_limited:15, mid cost
- **Reviewed:** 2026-12-09

## Run evidence
- Last 100 runs: 97 success / 3 failure
- Failures: 48265937899 (push on `fix/ml-retrain-requirements-pin`, 0 jobs — artifact),
  47500060205, 47494967835 (schedule, 2026-12-05 — checkout auth incident)

## Signature
- `rate_limited:15` is historical, not reproduced. The auto-commit step already has a 3-attempt
  retry loop (stash → `safe_push.sh` → up to 30s backoff); rate-limit surges likely came from
  repeated pushes under contention and are now buffered.

## YAML facts
- `on.schedule`: `33 * * * *` + workflow_dispatch (mode input)
- Env: `AUDIT_DB_PASS` fallback chain; `permissions: contents: write`
- Concurrency: group `mega-mutation-tracker`, `cancel-in-progress: false`
- `timeout-minutes: 10`; checkout `token: GH_PAT || github.token`
- Sync steps are `continue-on-error: true`; commit loop retries 3× with backoff

## Classification: **RECOVERED**
Recent failures are the systemic Dec-5 checkout-auth incident + push artifacts. No active
rate-limit in window; commit retry loop present.

## Recommended hardening
- Consider routing commit through `safe_push.sh` only (the inline loop duplicates it); keep the
  3-attempt backoff.
- `timeout-minutes: 10` is snug with checkout+pip+track+sync; watch for creep.
