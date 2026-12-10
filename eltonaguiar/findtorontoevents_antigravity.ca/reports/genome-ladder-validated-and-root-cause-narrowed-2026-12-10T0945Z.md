# 2026-12-10T09:45Z — the genome retry ladder now runs, and the real defect was that it retried the wrong thing

## The ladder is fixed (validated)

Run **`48505504322`** — the first run after #1943 — shows the previously unreachable steps executing:

| step | outcome | before #1943 |
|---|---|---|
| Deploy to findtorontoevents.ca (`FTP_*_50WEBS`) | **success** | success |
| Deploy to tdotevent.ca, try 1 (`FTP_*_TDOTEVENT`) | conclusion `success`, **outcome failure** | same (masked) |
| Pause before retrying | success | ran |
| Deploy, try 2 | **failure** - `FTPError: 530 Login authentication failed` | failure |
| Pause before the third attempt | **success** | **skipped** |
| Deploy, third attempt | **failure** - same 530 | **skipped** |

So the conditional is reachable and the run now reports the failure honestly instead of stopping after two attempts.

**Correction to my first read of this run:** the try-1 row displays `success`, but that is the masked `conclusion` of a
`continue-on-error` step - its `outcome` was failure, which is why the pause fired. Reading `conclusion` there is exactly
the mistake the corpus is built to catch.

## But the retries could never have worked

`ops-ftp-matrix` run **`48518033662`** logs in successfully with **all four** credential sets:

```
MAIN       OK  login works  ip=162.210.101.60
50WEBS     OK  login works  ip=162.210.101.60
TDOTEVENT  OK  login works  ip=162.210.101.60
GODADDY    OK  login works  ip=132.148.176.163
```

TDOTEVENT is a valid login on the **same host** as 50WEBS. And the tdotevent step declared
`server-dir: /findtorontoevents.ca/genome/` - the **same remote directory** the preceding 50WEBS step had just uploaded
`./genome/` into.

So the ladder was not recovering from a flaky login: it re-deployed bytes that were already there, 600 s of `sleep` at a
time, and turned the job red. It also never wrote to `tdotevent.ca`'s own docroot, which its name promises.

## Fix (#1969)

One step on the account proven working one step earlier, to the mirror's real docroot:

```yaml
- name: Deploy to tdotevent.ca
  with:
    server:   ${{ secrets.FTP_SERVER_50WEBS }}
    username: ${{ secrets.FTP_USERNAME_50WEBS }}
    password: ${{ secrets.FTP_PASSWORD_50WEBS }}
    local-dir: ./genome/
    server-dir: /tdotevent.ca/genome/
    protocol: ftps
```

Removed: three deploy steps, two `sleep 300` steps, every `FTP_*_TDOTEVENT` reference. `deploy-to-ftp` now has two steps
and no artificial delay.

## Status

**Verification pending** on dispatch `48519081761`. The deploy job runs last (~40 min in). If the new step fails, the
account is fine and the path is wrong - a one-line correction, not a credential problem.

## What this changes about the earlier hypothesis record

The corpus held "host-side FTP 530 lockout" as the cause. That is now **narrowed, not confirmed**: the same account logs
in fine from the matrix in the same period, while this specific action + account + `protocol: ftps` combination fails. The
duplicate-directory discovery explains why nobody noticed the difference for so long - the deploy that mattered was
succeeding every time, one step earlier.
