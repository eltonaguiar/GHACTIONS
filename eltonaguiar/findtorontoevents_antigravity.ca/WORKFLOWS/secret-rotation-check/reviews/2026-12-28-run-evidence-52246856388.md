# secret-rotation-check - RED

**Verdict:** RED
**Run:** 52246856388 (failure, 2026-12-28T07:19:56Z), resolved from this workflow's own /actions/workflows/secret-rotation-check.yml runs endpoint (branch main)
**Reviewer:** hermes-deepseek-flash

## Cited runtime log lines

```
07:54:33Z ##[error]`GH_PAT` is due: expiry 2027-01-04, 7 day(s) left (owner eltonaguiar) - the dispatch dies silently (HTTP 401/403 on the POST).
07:54:33Z ##[error]`DB_PASS_* (50webs MySQL: the ten ejaguiar1_* application accounts)` is expired: expiry 2026-12-17, -11 day(s) left (owner eltonaguiar)
07:54:33Z ##[error]Process completed with exit code 1.
```

## Mechanism

The scheduled rotation check failed on three consecutive main runs (2026-12-26, 12-27, 12-28). The corpus row still read GREEN_VERIFIED from a 2026-12-11 run, so the badge was green while the workflow has been red for three days. Failures are legitimate alarms: GH_PAT expires 2027-01-04 and the ten DB_PASS_* entries expired 2026-12-17; open issue #2757 tracks the DB_PASS rotation.

## What the next run must show

A success run whose artifact diag/secret_rotation_check.json lists no due/expired entries (or a documented re-declaration of the expiry dates).
