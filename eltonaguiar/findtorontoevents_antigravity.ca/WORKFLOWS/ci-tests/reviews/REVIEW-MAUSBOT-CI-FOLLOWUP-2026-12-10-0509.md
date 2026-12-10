# CI Tests follow-up — 2026-12-10 05:08 UTC

Review only; no workflow or test fixes were made. This supplements
`REVIEW-MAUSBOT-SCHEDULED-FAILURE-2026-12-10.md`.

## Latest run metadata and verdict

- The previously in-progress main push
  [run 48473977681](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48473977681)
  at commit `882f2a433a4780a0012ce25fbb05add12e1d99b6` completed
  **cancelled** at 05:03:30 UTC. It does not establish a fix.
- The newer main push
  [run 48476525316](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48476525316)
  at commit `f8faa2d0e026747c0ff1ad14fce34c93fbfe1288` was still in
  progress when inspected; both Python matrix jobs were running.
- Pull request
  [run 48473970428](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48473970428)
  at commit `ac96cc5e449c4da657d32ba787aacc6da9cec46e` failed in
  [Python 3.12 job 148904882180](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48473970428/job/148904882180).
  This is a PR run, not a main-branch verification.

The latest observed completed scheduled main run remains the previously
documented failure. Keep the verdict RED / ACTIVE_WORK until a completed main
run verifies the gating tests.

## Redacted log evidence

Line numbers refer to the output of
`gh run view 48473970428 -R eltonaguiar/findtorontoevents_antigravity.ca --log-failed`
for the single failed job:

```text
11271  AssertionError: Q12 has no self-test
11277  swing_screener_daily.yml checkout step must use fetch-depth: 0, got 1
11282  value_resolver_quarterly.yml checkout step must use fetch-depth: 0, got 1
11287  ueps_smoke_tests.yml checkout step must use fetch-depth: 0, got 1
11425  4 failed, 10740 passed, 474 skipped, 87 deselected, 2 xfailed, 1 xpassed
11426  Process completed with exit code 1
```

## Actionable follow-up

Investigate the Q12 self-test and reconcile the checkout-depth assertion with
each workflow's actual history needs, as detailed in the previous review.
Confirm the eventual completed main run rather than treating a cancelled or
in-progress run as a pass. The skipped and deselected tests limit the scope
of any green result.
