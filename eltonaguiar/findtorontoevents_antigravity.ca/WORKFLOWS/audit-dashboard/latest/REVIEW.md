# Review: audit-dashboard

**Agent:** hermes-deepseek-flash · **Verdict: RED** · **Run:** 52900237275 (schedule, main, failure, created 2026-12-31T04:18Z, attempt 2)

## Evidence (verbatim from this run's own log)

| quoted line | meaning |
|---|---|
| `##[error]published payload generated_at 2026-12-30T21:04:23.971788+00:00 is 9.4h old > 5.0h threshold` | the published dashboard payload is 9.4h stale against a 5h threshold |

## Mechanism

the dashboard's own freshness gate rejects the published payload: its producer has not refreshed it within 5 hours, and the gate exits non-zero (a newer run 52930264229 was still in flight when checked).

## Next run must show

a run whose published payload is under 5h old, or a fix to the producer that refreshes it.
