# The incomplete-checkout class: 19th failure, and why both earlier explanations fail

## The 19th

`torontoevent-deploy-riseoftheclaw.yml`, run `50924421244`, 2026-12-21T23:23Z, `gx10-arm64-linux`.
Three steps failed, one cause:

| step | error | reality |
|---|---|---|
| Run Live Trading Pipeline | `can't open file '.../KIMI_RISEOFTHECLAW/live_scanner.py'` | 449,228 B at HEAD |
| Deploy via FTP | `ModuleNotFoundError: tools.ftp_deploy_guard` | 6,824 B at HEAD |
| Verify deployment | `deploy_stamp.json run_id != GITHUB_RUN_ID` | FTP aborted at import, so no new stamp was written |

## Why this one matters

This workflow sets **no** `sparse-checkout:` and **no** `filter: blob:none`. That removes both
mechanisms proposed in this corpus:

| proposed cause | status |
|---|---|
| stale `core.sparseCheckout` / `skip-worktree` | not configured here; SSH peer measured both absent on the runners |
| blobless partial clone (`promisor=true`) | not configured here |

So the honest statement of the class is narrower than either write-up:

> On a reused self-hosted gx10 workspace, `actions/checkout` can exit 0 while the working tree
> is incomplete. The inherited field differs per workspace, and in at least this case there is
> no relevant field at all.

## A false signal, recorded so it is not repeated

The log path looks doubled:

```
/home/eaguiar2015/runner-b/_work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/KIMI...
```

That is normal Actions layout. A **successful** run of the same workflow carries the identical
path. Anyone diagnosing from the red run alone will invent a "doubled PYTHONPATH" cause; read
the passing case first.

## What the repo can do (detection)

PR #2547 adds `Assert required files are present` right after checkout: it names each missing
file, exits 1, and prints

```
index entries: N; skip-worktree bits: N; core.sparseCheckout=unset
```

so the next occurrence is diagnosable without SSH.

## What only the runner can do (repair)

Ephemeral runners, or a `_work` wipe between jobs, then `git fsck --connectivity-only` per
workspace. No PR closes this from the repo side, and two attempted repairs (#2545, #2546) both
clear state the peer measured as already absent.

## Count correction

Session counts, each true only for its window:

| when | count | unit |
|---|---|---|
| 23:15Z | 34 | failed runs, 18:09-23:06Z |
| 23:55Z | 18 | workflows whose latest run failed on 2026-12-21 |
| 04:10Z | **19** | same, after this run landed |
