# PR #2743 - route active FTP deploys to GitHub-hosted runners: review

**Tick:** T333 (2026-12-25 03:05Z / 2026-12-24 22:05 EST)
**PR:** https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/2743
(`fix/godaddy-ftp-hosted-runners`, head `553ddaca139ae2833849959f7b5736acacb5956a`, base `main`,
21 files, +246/-18, MERGEABLE/CLEAN, all 20 checks SUCCESS incl. test 3.12 shards 1-3, actionlint,
Gitleaks, coverage ratchet)

**Verdict: merge-ready / approve.** The central claim - that GitHub-hosted runners can reach the
FTP/MySQL targets this LAN cannot - is re-derived below from run logs, not from the PR body.

## What the PR does

18 workflows move `runs-on` off the `gx10` pool (`[self-hosted, gx10]` or
`vars.ACTIONS_RUNNER_LABEL`, which equals `gx10`) onto `ubuntu-latest`; one doc comment added in
`docroot-retire.yml`; a new guard test `tests/test_ftp_deploys_on_hosted_runners.py` (80 lines)
pins the 18 `runs-on` lines; `updates/2026-12-25-ftp-deploys-off-gx10.md` explains it.

## Evidence 1 - the LAN blackhole is real (own probe, this workstation)

TCP connect, 6 s timeout, 2026-12-24 ~22:0x EST:

```
torontoevent.net       132.148.176.163  21/80/443/22 -> TimeoutError
www.torontoevent.net   132.148.176.163  21/80/443/22 -> TimeoutError
findtorontoevents.ca   162.210.101.36   21/80/443    -> CONNECTED (22 -> timeout)
tdotevent.ca           162.210.101.36   21/80/443    -> CONNECTED (22 -> timeout)
```

Matches T332 (same finding from gx10 and the desktop) and issue #2741.

## Evidence 2 - GoDaddy FTP works from a hosted runner (run 51695815200)

`Mirror: findtorontoevents.ca -> torontoevent.net`, conclusion success, runner identity
`runner_group=GitHub Actions`, labels `['ubuntu-latest']` (via
`repos/.../actions/runs/51695815200/jobs`). Step 6 is literally named `Upload to *** (GoDaddy FTP)`
(the host is a masked secret, so the PR body's string "Upload to torontoevent.net complete" cannot
appear verbatim in the log). The step's own runtime output:

```
2026-12-25T01:00:53.0714707Z  Upload to *** complete
```

Counting `Transferring file` lines in that step: **384 lines, 384 unique paths** - the PR's "384
files" number reproduces exactly. So the claim is right, but cite it as `Upload to *** complete`
(the log's real text), not the unmasked host name.

## Evidence 3 - MySQL host works from a hosted runner (run 51698018115)

`MySQL Trading Picks Sync`, success, `runner_group=GitHub Actions`, labels `['ubuntu-latest']`:

```
2026-12-25T01:02:12.0358202Z   [..] Connecting to mysql.50webs.com...
2026-12-25T01:02:12.0358389Z   [OK]  Connected to MySQL (mysql.50webs.com)
2026-12-25T01:02:12.0360676Z   [OK]  Sync complete: 4075 upserted, 7301 dedup skipped, 0 errors
```

This is what makes moving `db-sync-to-mirror.yml` / `db-sync-tmp-reaper.yml` safe: neither needs the
LAN or a static-IP allowlist.

## Evidence 4 - the guard test catches a revert (re-derived, host CPython 3.14.10, pytest 9.2.0)

- Head, untouched: `tests/test_ftp_deploys_on_hosted_runners.py` -> **19 passed** (0.36 s).
- `deploy-findcryptopairs-ftp.yml` `runs-on: ubuntu-latest` -> `[self-hosted, gx10]` ->
  **1 failed, 18 passed**: `AssertionError: deploy-findcryptopairs-ftp.yml: runs-on="['self-hosted',
  'gx10']"`. File restored byte-identical afterwards (`restored: True`).

So the test is not vacuous.

## Semantics check on the moved workflows

Grep over all 18 moved files for LAN/local-only dependencies (`192.168.`, `localhost` server, docker,
ssh keys, `/home/`): none. Every FTP/DB target is a public host (50webs `ftps2.50webs.com` /
`mysql.50webs.com`, GoDaddy via `FTPGODADDYHOST_TE_DOTNET`); the only privileged step is
`sudo apt-get install lftp`, which hosted runners allow.

## Non-blocking notes

1. Stale comment in `db-sync-to-mirror.yml` (~line 342) still says "this is a self-hosted, reused
   runner and /tmp survives between runs"; the reset steps were kept, but the comment now misleads.
2. Scope: ~14 FTP-deploy workflows still run on `vars.ACTIONS_RUNNER_LABEL` (= gx10),
   e.g. `deploy-movies-status-oracle.yml`, `deploy-movieshows-all.yml`, `fix-ghost-cards.yml`,
   `algorithm-competition-refresh.yml`, `deploy-fte-*.yml`. Most target the healthy 50webs host, but
   `deploy-movies-status-oracle.yml` also targets the GoDaddy host and will stay red from gx10 until
   the LAN's egress to 132.148.176.163 is restored. A follow-up, not a blocker.
3. Short `timeout-minutes: 5` on several moved jobs is unchanged; hosted-runner cold start plus
   `apt-get install lftp` fits in 5 min in the evidence run (lftp installed in ~8 s), so no action.

## Not established

- Why 132.148.176.163 is blackholed from this LAN (host firewall vs upstream egress filtering) - the
  hosted runner reaching it points at network/egress, not a dead server.
- I did not run the full repo test suite, only the new test file plus the revert check.

## Not done

- Did not merge #2743 (owner's PR; merge decision left to the owner).
- Did not review the remaining gx10 FTP workflows or the digest entries.
