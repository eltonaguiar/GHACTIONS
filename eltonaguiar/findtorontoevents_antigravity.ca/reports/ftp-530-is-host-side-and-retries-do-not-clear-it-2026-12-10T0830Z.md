# 2026-12-10T08:30Z — the FTP 530 is host-side, and a 60-second retry does not clear it

## What the row said, and what is true now

`genome-daily-pipeline` carries `RED` for `FTPError: 530 Login authentication failed` at Deploy to tdotevent.ca, with a note
recording "5 of 25 runs failed". Re-measured: **six consecutive failures** - 22:55, 00:37, 00:53, 03:19, 06:26, 07:54Z.

A 3-attempt retry (try1 -> `sleep 60` -> try2 -> `sleep 90` -> try3) was added today. Run `48499756358` (07:54) shows it
does not work:

| step | result |
|---|---|
| Deploy to tdotevent.ca (`id: tdot_try1`, `continue-on-error: true`) | `conclusion: success` - but its **`outcome` was failure**, which is what fired the pause |
| Pause before retrying | ran (proof try1 failed) |
| Deploy to tdotevent.ca (retry after a 530) | **failure** |
| Pause before the third attempt | skipped |
| Deploy to tdotevent.ca (third attempt) | skipped |

So two attempts a minute apart were both rejected with 530.

## It is not this workflow's secret

- `audit-dashboard` deployed to the **same host** at 05:40 today: `tdotevent.ca: OK (1649s, files uploaded so far=3619)`,
  and its read-back confirmed the surface served that run's payload.
- `ops-ftp-docroot-probe` (run `45793728964`) fails with the same `530 Login authentication failed` against
  `162.210.101.60` - a different workflow, different code path, same rejection.

Same account, same server, works in one window and refuses in another. That is a host-side login/connection limit, not a
credential, and not something the repo can fix by editing the action.

## What the repo can do

1. **Back off longer than the lockout.** 60 s is too short - both attempts failed inside a minute. `sleep 300` between
   attempts costs five minutes on a job that only runs a few times a day.
2. **Do not overlap FTP deploys.** `audit-dashboard` holds a session for up to ~27 minutes (1,649 s for one target). If the
   host allows one or two concurrent logins, everything else gets 530 while it runs.
3. **Keep failing.** The current try1 is `continue-on-error: true`, which is exactly the mask that let the 18:17 run report
   green over this same 530; the second attempt is un-masked, so the job still goes red - that part is right.

The durable fix (raising the host's per-IP connection limit) is outside the repo.

## Also in this pass

Two other defect rows remain and were not touched: `alpha-engine-live` (its `sports_edge_finder` 1045 now emits a visible
`::error` since #1940, but the GRANT is still missing) and `worldclass-pipeline` (several of its five runtime failures are
recorded as fixed since #1903/#1905 - that row is a candidate for re-verification, not for editing on assertion).
