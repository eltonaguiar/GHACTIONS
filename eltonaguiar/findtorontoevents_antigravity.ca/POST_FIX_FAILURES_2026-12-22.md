# Post-00:45Z failures, all three read (2026-12-22T01:05Z)

Read via neo's signed-in checks-log route (REST quota exhausted).

| workflow | run | decisive line | class |
|---|---|---|---|
| gha-summary-report | 50939305622 | `HTTP 403: API rate limit exceeded for user ID 38769710` (its own GitHub API call) | EXTERNAL / self-contended by our sweep volume - backoff would fix it |
| Backfill Missing Audit Trail Sources | 50938264398 | `pymysql.err.OperationalError: (2013, 'Lost connection to MySQL server during query (timed out)')` | EXTERNAL - server dropped a long query; retry or batching would harden it |
| [torontoevent.net] Goldmine Tracker | 50939013111 | `archive: ok is not true (error: 'timeout or blocked')` | EXTERNAL - upstream, same as the 18:36Z instance |

None is a new code defect. Two of the three fail on a timeout or a limit, so the workflows are more fragile to slow dependencies than to logic.

Also open, and not closable by me:
- 43384's three fixes (#2535, #2555, #2556) have no confirming scheduled run yet (gha-quality-framework newest main run 00:32Z FAILURE, spike-scanner 00:41Z). Only the scheduler can settle them.
- Sports CLV had three consecutive successes (00:30Z, 00:48Z, 00:57Z) after failing all evening; the next full sweep confirms and the RED would then be stale.
