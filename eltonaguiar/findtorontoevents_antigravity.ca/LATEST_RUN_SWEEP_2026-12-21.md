# Latest run sweep: eltonaguiar/findtorontoevents_antigravity.ca

2026-12-21T23:1xZ, read through BrowserOS neo (GitHub REST API was rate-limited), main branch only.

Coverage: 40 pages of runs -> 237 workflows with a main-branch run (of 397 active entries).

| latest conclusion | workflows |
|---|---|
| SUCCESS | 200 |
| PENDING | 20 |
| QUEUED | 8 |
| FAILURE | 5 |
| IN_PROGRESS | 3 |
| SKIPPED | 1 |

## The 5 failures

| workflow | run | created | read |
|---|---|---|---|
| Clean Ledger v2 Rebuild | 50865840400 | 2026-12-21T18:09Z | gx10 job: `python: can't open file .../tools/build_clean_ledger_v2.py: No such file or directory`. The script IS on main now, so the run used a stale checkout. |
| Buy Now Analysis & Tracking | 50870746234 | 2026-12-21T18:35Z | exit 1 after `Path '<file>' not uptodate; will not remove from working tree` for several files: a dirty runner workspace, not a code failure. |
| Goldmine Tracker - Archive & Maintain | 50871033483 | 2026-12-21T18:36Z | one-off `timeout or blocked` from findtorontoevents.ca; the endpoint answers 200 <0.4 s now and later runs were green. |
| DB Connectivity Probe (GitHub-hosted runner) | 50915591833 | 2026-12-21T22:33Z | pymysql installed but not importable in the running interpreter; PR #2534 fixes it. |
| Sports CLV Closing Capture | 50919670408 | 2026-12-21T22:56Z | 0 Pinnacle rows in 25h; parked as lowest priority by the user. |

Common thread for the first two: self-hosted runner workspaces that are stale or dirty. The jobs should clean their checkout (or the runner should be re-registered with a fresh workspace) rather than fail on leftover files.
