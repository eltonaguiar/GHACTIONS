# CI Tests scheduled failure follow-up — 2026-12-10

Review only; no workflow or test fix was made. This supplements the earlier
CI Tests review and does not replace it.

## Verdict and run metadata

The latest completed main run observed at 04:48 UTC was a failure:
[run 48472152698](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48472152698),
attempt 1, schedule event, main commit `bd2d912ada1a9ed3b4e95a29948345ba1e3d6621`,
created 04:28:01 UTC and completed 04:38:46 UTC. Both Python matrix jobs
failed. The newer main push [run 48473977681](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48473977681),
commit `882f2a433a4780a0012ce25fbb05add12e1d99b6`, created 04:42:31 UTC,
was still in progress when inspected; its outcome was unknown.

## Redacted log evidence

Line numbers are from `gh run view 48472152698 --job 148898796750 --log`
for the [Python 3.12 job](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48472152698/job/148898796750).
Only the relevant assertion text and summary are reproduced:

```text
12220  AssertionError: Q12 has no self-test
12226  AssertionError: swing_screener_daily.yml checkout step must use fetch-depth: 0, got 1
12231  AssertionError: value_resolver_quarterly.yml checkout step must use fetch-depth: 0, got 1
12236  AssertionError: ueps_smoke_tests.yml checkout step must use fetch-depth: 0, got 1
12374  4 failed, 10740 passed, 474 skipped, 87 deselected, 2 xfailed, 1 xpassed
```

The Python 3.11 job also reported the same four failures. These are failed
gating tests, not evidence that the whole application is broken. The previous
tracker's green verdict is stale for this completed run.

## Actionable follow-up

1. Add and verify Q12 self-test coverage for the quality framework; the
   [test](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/bd2d912ada1a9ed3b4e95a29948345ba1e3d6621/tests/test_gha_quality_framework_q11.py#L116-L118)
   asserts that all declared rules are covered.
2. Reconcile the full-history checkout policy
   ([test lines 196–218](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/bd2d912ada1a9ed3b4e95a29948345ba1e3d6621/tests/test_ueps_workflow_yaml.py#L196-L218))
   with the three workflows' documented shallow checkouts:
   [swing](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/bd2d912ada1a9ed3b4e95a29948345ba1e3d6621/.github/workflows/swing_screener_daily.yml#L56-L62),
   [value resolver](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/bd2d912ada1a9ed3b4e95a29948345ba1e3d6621/.github/workflows/value_resolver_quarterly.yml#L61-L67),
   and [smoke tests](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/bd2d912ada1a9ed3b4e95a29948345ba1e3d6621/.github/workflows/ueps_smoke_tests.yml#L56-L61).
   Verify each workflow's actual history needs before changing either the
   assertion or checkout depth; blindly forcing full history could undo a
   deliberate performance improvement.
3. Check the newer run and a completed main run after any fix. The 474 skips
   and 87 deselections also limit what this suite establishes.
