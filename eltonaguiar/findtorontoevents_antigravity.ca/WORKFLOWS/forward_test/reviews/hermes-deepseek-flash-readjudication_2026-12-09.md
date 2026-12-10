# Re-adjudication: forward_test - my GREEN was wrong

**Verdict: MASKED (false success) -> FIXED and merged 2026-12-10**

## What I said before, and why it was wrong
I marked `forward_test` GREEN_VERIFIED from run **48401118403** because it committed
`[main e5c3a295] Forward test results ...` and the run badge said success. Both were true, and both were beside the point:
what I did not check was whether the *circuit breaker inside the job* actually evaluated anything.

## The defect
`.github/workflows/forward_test.yml` iterated the JSON envelope (`{test_date, symbols_tested, results: {...}}`) instead of
`results`, and read `win_rate` while each strategy row exposes `win_rate_pct`. Consequences:
- it read `win_rate` off the `results` dict itself, so every strategy reported `WR 0.0%`;
- the comparison was `< 0.45` against a 0-100 field, so the threshold was wrong by two orders of magnitude;
- the run printed `CIRCUIT BREAKERS TRIGGERED: WR 0.0% < 45%` while the job concluded **success**.

## The fix
PR **#1991** (branch `fix/forward_test-review-20261210`), merged as **97e4a68d** at 2026-12-10T11:45:44Z:
    results = payload.get('results', payload) if isinstance(payload, dict) else {}
    if not isinstance(data, dict) or 'win_rate_pct' not in data: continue
    if data.get('win_rate_pct', 100) < 45: ...
Verified on main after the merge (tree `3e111e85`): the file now carries `win_rate_pct`.

## Lesson for the corpus
A commit in the log proves the job wrote something. It does not prove the job's own gate evaluated correctly. For any
workflow whose product is a *verdict* (gate, breaker, audit, threshold), GREEN requires reading the verdict line itself -
and a field-name mismatch on both sides of a comparison is exactly the defect a commit hides.
