# A guard test stopped my deploy change — reverted — 2026-12-09 (wakeup 96, correction)

## What happened
I landed three commits so `audit-dashboard` would not FTP-publish a payload its own post-merge gate refused:
`6c902d36` (hook propagates exit 3), `13ef7d73` (push helper re-exits the hook's code), `f957ce5a` (workflow sets
`PUBLISH_REFUSED=1`, deploy adds `env.PUBLISH_REFUSED != '1'`).

Then I added `.github/scripts/**` to `ci-tests`' path filter (`3fd29160`) — which forced the suite to finally run
against those helpers. Result on both legs:

```
FAILED tools/tests/test_audit_deploy_per_target.py::test_deploy_step_still_runs_after_an_upstream_failure
  AssertionError: only the recording-stamp gate may narrow the deploy condition
= 1 failed, 10361 passed, 68 skipped, 87 deselected, 2 xfailed, 1 xpassed
```

All **12** `tests/test_push_with_cadence_backoff.py` cases passed — including `test_post_merge_hook_runs_before_every_push`
and `test_unpublishable_ref_reports_competing_sha_and_fails` — so the exit-3 propagation is fine.

## Why the test is right and I was wrong
`tools/tests/test_audit_deploy_per_target.py:77-91`:

```python
def test_deploy_step_still_runs_after_an_upstream_failure(deploy_step):
    """The publish must survive a lost commit/push race, but not a failed stamp gate.
    ...pin both halves: `always()` first, and only the stamp outcome may narrow it."""
    cond = deploy_step.get("if") or ""
    assert cond.startswith("always()"), (...)
    extras = [c.strip() for c in cond[len("always()"):].split("&&") if c.strip()]
    assert extras == ["steps.recording_stamps.outcome != 'failure'"], (
        "only the recording-stamp gate may narrow the deploy condition, got %r" % extras)
```

That is an **exact-equality** assertion. It is not "the stamp gate must be present" — it enumerates the *only*
permitted extra clause. My addition was a policy change to that invariant, and the test refused it, correctly and
immediately. This is the third time today a test encoded a decision I was about to overwrite; it is also the first
time the gate was there to catch me before the change mattered.

## What is reverted, what stays
- **Reverted `b7037660218f`**: the workflow's deploy condition is byte-for-byte
  `always() && steps.recording_stamps.outcome != 'failure'` again, and the push call is unwrapped.
- **Kept `6c902d36` + `13ef7d73`**: propagating the gate's exit code through the two shell helpers. They change no
  behaviour a caller observes except making exit 3 visible instead of collapsing it to 1, and all 12 cadence tests
  passed with them in place.
- **Kept `3fd29160`**: `ci-tests` now runs when `.github/scripts/**` changes. That alone is why this was caught —
  before it, the four push helpers that every workflow depends on were outside the test gate.

## The open policy question, stated for the owner
Should a payload the post-merge gate **refused** (exit 3, `REFUSING: two contradictory rows`) be deployed to three
FTP sites for 47 minutes? Today: yes, by the same clause that protects against stale-site-on-push-race. Changing it
means amending `test_audit_deploy_per_target.py` — deliberately, with that test's own docstring extended — not
slipping a second clause past it.

The two trigger conditions are now distinguishable in code (exit 3 vs anything else), which is what the reverted
workflow clause would have consumed. The decision is the owner's; the plumbing is ready.

## Deferred verification (API core quota was exhausted, 5000/5000, reset 09:43:58Z)
Now that quota is back, the remaining checks are the `copy-trader-intelligence` 09:53Z run (expect two
`SKIPPED, <KEY> not set` lines) and a green `ci-tests` on the next run after this revert.
