# ci-tests — RED (at capture; fix merged)

**Run:** 48179648733 (pull_request, a68ed67a, 2026-12-08T22:58Z)
**Evidence:** latest/LOG_MISSING.md — log not committed yet (redaction gate, DESIGN.md §5)
**Verdict:** RED — three deterministic test failures, both matrix legs (3.11 / 3.12).
**Cause:** two independent defects in the same gating step
  1. `tests/test_cost_readers_fail_loud.py` built a registry with no frozen horizon block
     after `d561600b69bb` made one mandatory → `build()` raised before the cost assertions.
  2. `tools/tests/test_audit_deploy_per_target.py` pinned the literal `if: always()` after
     `#1633` narrowed the dashboard publish gate to `always() && steps.recording_stamps.outcome != 'failure'`.
**Fix:** both merged in #1685; the DSR/TD-1 halves landed upstream in `4d2be31e45ff`.
**Re-verify:** next `CI Tests` on main must be green; if either test reappears, the gate was
re-narrowed without its test.

## What the run did

| job | conclusion | notes |
|---|---|---|
| test (3.11) | failure | 3 failed, ~10.2k passed |
| test (3.12) | failure | same three |

## Log evidence

Not committed yet: the log contains production DB passwords and the corpus repo is public.
See `latest/LOG_MISSING.md`. The two assertions are quoted verbatim in #1685's doc.

## Side effects observed

- [x] concrete entity named in the log (10,251 tests collected, 3 named failures)
- [ ] artifact uploaded
- [ ] commit / push

## Open questions

- Does `ci-tests.yml` still run two matrix legs for the same commit? If so, that is 2x
  runner cost for identical results on a queued fleet.

## 2026-12-27 batch-105 re-verification

Verdict stays `GREEN_VERIFIED`; this is now backed by run id + runtime log, not the badge. Run **52056087445** resolved from this workflow's own runs endpoint: event `schedule`, head branch `main`, head sha `164c316526824b71f2e8d3f4535a40b00ea1a08b`, created 2026-12-27T04:21:11Z, conclusion `success`.

- `2026-12-27T04:22:05.6976645Z 103 passed in 0.61s`

Note: Quoted line is from the 3.11 interpreter-sentinel job; the 3.12 shard jobs also completed and uploaded coverage artifacts.
