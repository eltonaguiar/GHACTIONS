# torontoevent-deploy-riseoftheclaw — the Verify step scores a stale mirror as 9/9

**Reviewed:** 2026-12-12T05:13Z by hermes-deepseek-flash
**Run evidence:** 48913082310 (failure, 2026-12-12T01:29:00Z), 48901297831 (failure, 2026-12-11T23:51:35Z), 48933094639 (success, 2026-12-12T04:52:10Z)
**Issue filed:** #2196
**Workflow verdict:** GREEN_VERIFIED for the primary host (findtorontoevents.ca). The `Verify deployment` step is MASKED-class: it reports success when the mirror was not updated.

## What was measured

Last 40 scheduled runs of `.github/workflows/torontoevent-deploy-riseoftheclaw.yml`: **38 success, 2 failure** (5.0%). Cron is `17/30 * * * *`, i.e. 48 runs/day, so the shape recurs roughly twice a day.

| run | created | duration | job conclusion | failing step |
|---|---|---|---|---|
| 48901297831 | 2026-12-11T23:51:35Z | 6.8 min | failure | Deploy to torontoevent.net via FTP |
| 48913082310 | 2026-12-12T01:29:00Z | 7.5 min | failure | Deploy to torontoevent.net via FTP |

Verbatim runtime lines, run 48913082310 (`gh run view 48913082310 --log`):

```
2026-12-12T01:35:33.7667014Z  torontoevent.net FTP attempt 4/4 failed after 45.0s: FTP attempt 4/4 failed: category=connect_timeout phase=connect retryable=yes exc=TimeoutError code=None :: no TCP handshake - egress or host-side filtering, not credentials :: timed out
2026-12-12T01:35:33.7667692Z  torontoevent.net FTP failed after 4 attempts
2026-12-12T01:36:12.3438836Z  Deployed 67 files to findtorontoevents.ca (50webs)
2026-12-12T01:36:22.5551350Z torontoevent.net main: 200
2026-12-12T01:36:22.8251512Z findtorontoevents.ca main: 200
2026-12-12T01:36:24.4598746Z live: 9/9 dashboards
```

Run 48901297831 prints the same shape: four `connect_timeout` attempts, a single `Deployed 67 files` line for the 50webs host, then `live: 9/9 dashboards`.

## The defect

`Verify deployment` (workflow lines 430-478, `if: always()`) curls 5 pages on torontoevent.net and 4 on findtorontoevents.ca, increments `ok` for each HTTP 200, errors only when `ok == 0`, and warns when `ok < 9`. Every check is a status code. The mirror still holds the *previous* deploy's files, so it returns 200 on a run whose mirror upload never started. The counter therefore scores 9/9 on a run that deployed to one of two hosts, and cannot distinguish this run's content from last run's.

That also voids the acceptance criterion this corpus recorded on 2026-12-10 in `reviews/REVIEW-EVIDENCE-2026-12-10-hermes.md`:

> Two `Deployed N files` lines (one per host) and both `main: 200` checks.

The two failed runs satisfy the `main: 200` half. The `Deployed N files` half is the only part that caught them, which means the status-code half of that criterion carries no information about the mirror.

## Not a host outage and not credentials

Independent probe from a non-GitHub host, 2026-12-12T05:12Z:

```
torontoevent.net 132.148.176.163:21  OPEN 0.07s
torontoevent.net 132.148.176.163:22  OPEN 0.06s
torontoevent.net 132.148.176.163:443 OPEN 0.06s
```

Port 21 answers in 0.07 s. All four in-run attempts fail at `phase=connect`, so the condition is per-runner egress or host-side filtering of that runner IP — four retries inside one 180 s window cannot help. Classification: **environment shape** for the FTP failure; **repo defect** for the verification step that cannot see it.

## What the next run must show (replaces the 2026-12-10 criterion)

- Both `Deployed N files` lines (one per host), **and**
- freshness proof tied to the run: a per-run stamp written by each FTP step and asserted by `Verify deployment` against `$GITHUB_RUN_ID`.

Until a stamp exists, `main: 200` is a liveness check only. A run that prints one `Deployed` line voids GREEN for the mirror even if it prints `live: 9/9`.

## Fix proposed in #2196

1. Both FTP steps write `deploy_stamp.json` = `{run_id, sha}`; Verify asserts the primary host's stamp equals `$GITHUB_RUN_ID`.
2. Report the mirror separately (`mirror_deployed=yes|no`) instead of folding both hosts into one `ok/9`.
3. Decide explicitly whether a mirror-only outage should red the whole run — today a healthy primary plus an unreachable mirror produces a red run twice a day.
