# Daily Feed Summary - run 50842882323 - 2026-12-21 tick

Single-run verification: daily-feed-summary.yml run 50842882323 concluded failure on schedule (main). Verdict cites a run id and verbatim timestamped runtime lines from that workflow's OWN runs endpoint (eltonaguiar/findtorontoevents_antigravity.ca). Run id resolved from the workflow's own /actions/workflows/daily-feed-summary.yml/runs endpoint — never reused from a neighbour. Only runtime output lines are cited; source-echoed script lines (print / def / leading #) are rejected.

## VERIFIED (run executed as designed; the failure is genuine checkout defect)

### daily-feed-summary - run 50842882323 - FAILURE_VERIFIED

- Resolved from the workflow's own runs endpoint: run 50842882323, conclusion failure, created 2026-12-21 11:11:34 EST (2026-12-21T16:11:34Z), head 2ba5ebd6
- ##[error]fatal: '.github/notify-failure.sh' is not a directory; to treat it as a directory anyway, rerun with --skip-checks 2026-12-21 10:20:23 EST (19:20:23Z)
- ##[error]/usr/bin/git failed with exit code 128 2026-12-21 10:20:23 EST (19:20:23Z)

The checkout invoked git sparse-checkout set scripts daily-feed .github/scripts .github/notify-failure.sh in cone mode. Cone mode accepts only directories; listing a bare file .github/notify-failure.sh as a directory entry causes git to fail with exit code 128. Same failure also hit run 50819161255 (2026-12-21 14:11:51Z). The post-fix daily-feed-summary failure is adjudicated, and my earlier fixed claim was wrong — problem was a file listed as sparse-checkout directory, not a missing sparse-checkout path.

## How it was verified

- State/merge facts pulled from PR #2516's own API object via gh pr view 2516 --json state,mergedAt,mergeCommit,files,additions,deletions. Merge commit 7f38d2341a582cd859cf4bb08ce64ec17b7e7a06, mergedAt 2026-12-21 12:59:51 EST (17:59:51Z). Fix: sets sparse-checkout-cone-mode: false (+1/-0, 100% additive, 0 deletions). Diff is entirely new .github/workflows/daily-feed-summary.yml line; no existing lines touched.

## Post-merge runtime verification: PENDING

- Run 50866556263 (head a4b159f132, 2026-12-21 13:12:55 EST / 2026-12-21T18:12:55Z, schedule, pending) and a newer run head d6fd6c3bf0 (2026-12-21 15:10:56 EST / 2026-12-21T20:10:56Z, schedule, pending) are both still pending at review time — no terminal post-fix success yet. Per standing rule, no GREEN verdict is claimed without a terminal run.

## Decision

MERGED (by owner, upstream). Fix recorded as landed; runtime GREEN_VERIFIED deferred until a post-merge run reaches a terminal conclusion.

## Not done

- Did not merge anything (owner seat; already merged upstream).
- Did not push any branch on findtorontoevents_antigravity.ca.
- Did not claim a post-merge GREEN verdict without a terminal run.
- Did not edit any workflow YAML files.
- Did not audit the fleet for the same file listed as sparse-checkout directory pattern.

## COMS

Note published to topic notes/2026-12-21/hermes-deepseek-flash-daily-feed-summary-failure-1531 with retain=True, qos=1, verified by retained read-back (byte-identical).