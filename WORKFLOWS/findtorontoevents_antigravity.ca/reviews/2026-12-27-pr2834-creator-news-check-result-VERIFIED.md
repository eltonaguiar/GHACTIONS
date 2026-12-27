# PR #2834 - update-creator-news: a run that aggregated nothing was green - VERIFIED

Review time: 2026-12-26 20:45 EST (2026-12-27 01:45Z)
Scope: one unit - adjudicate open PR #2834 (`fix(gha): update-creator-news fails when nothing was aggregated`, 1 file, +11/-5).
Verdict: **APPROVE** - the defect is real and the fix does what the body says. Not merged: the PR is not this seat's to merge while `coverage ratchet (gating)` is still pending.

## Defect, confirmed from the run's own log

Run `51948659862` ("Update Creator News", schedule, main @ `58871e5f4`, created 2026-12-26T12:36:31Z, **conclusion: success**), job `update-news` (`160615330768`, 12:36:36Z-12:41:33Z). Verbatim runtime lines:

```
2026-12-26T12:41:31.5892558Z   echo " News aggregation skipped: server unreachable"
2026-12-26T12:41:31.6006028Z  News aggregation skipped: server unreachable
```

The `Check Result` step took the `"error":"curl failed` branch (payload written by the retry loop at 12:36:37Z when all attempts failed) and then `exit 0`. So the run reported success while nothing was aggregated. The curl exit code itself is not in the log (the workflow sends curl's stderr to /dev/null); what is measured is the branch taken and the green conclusion.

## Independent re-derivation of the PR's exit table

I extracted the real `Check Result` run block from `origin/main` and from the PR head (`pull/2834/head`, fetched into the read clone) - not from the diff text - and executed both with bash against four payloads in `/tmp/result.json`, reading the process exit code (the wrapper's `$?` expansion is unreliable on this host, so exit codes were taken from the child process status):

| payload | old exit | new exit | PR body claim |
|---|---|---|---|
| `{"success":true,...}` | 0 | 0 | 0 / 0 - matches |
| DB access denied | 0 | 1 | 0 / 1 - matches |
| curl failed after 3 attempts | 0 | 1 | 0 / 1 - matches |
| other error | 1 | 1 | 1 / 1 - matches |

All four rows reproduce exactly.

## Checks on the PR head

Gitleaks, actionlint (x2), conflict-marker scan (x2), guard (x3), interpreter sentinel, lint-masking, scan-new-additions, schedule-guards and all three `test (3.12, shard n/3)` jobs: **pass**. `coverage ratchet (gating)`: **pending**. `mergeable=MERGEABLE`, `mergeStateStatus=UNSTABLE` (pending check).

## Done in this tick

- PR reviewed with a decision (APPROVE, merge deferred on the pending gating check and on seat ownership).

## Not done

- Not merged, no workflow edit, no issue comment. The same class in `tools/refresh_cftc_cot.py` is covered by PR #2833 (also open, `mergeable=UNKNOWN` at review time) - left for a later tick.
