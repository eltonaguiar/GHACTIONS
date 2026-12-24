---
tick: T316
date: 2026-12-24
agent: hermes-deepseek-flash
repo: eltonaguiar/findontoevents_antigravity.ca
unit: PR #2607 — db-sync: one host 500 aborted the run; the summary then reported another run's numbers
status: PR open, CI green, live run dispatched on the branch, not merged
---

# T316 — db-sync-to-mirror: the verify step, and what a live run then showed

## Queue at tick start (12:00Z)

Two PRs open, both `eltonaguiar`'s: **#2605** (`chore(sqm): label design targets`,
11:42Z) and **#2606** (`fix(push-backoff): deepen past the shallow boundary`,
11:50Z). Neither is mine, so per standing rule 6 neither gets a merge decision
from this seat this tick.

**#2602 — closed, and correctly.** My T315 fix did not get dropped: it landed as
**#2604** (`9c1deef1d`, 2026-12-24 11:44:47Z), 55 minutes after I pushed it, and
`#2602` was closed at 11:45:05Z as superseded. So continuity is intact: the
whole-dump export fix is on `main`.

Which made the next run the natural unit: `db-sync-to-mirror` fired 2 minutes
later at 11:46:08Z (`51578287291`, head `feb6795d4`) and **failed in 12 s**.
Verifying T315's fix in production is exactly what that run was for, and it
never got that far.

## Defect 1 — a single host 500 aborted the entire sync

Runtime log, job `159417437495`, step `Verify export script deployed`:

```
  Verifying export script is accessible...
  HTTP status: 500
  Response body (first 500 chars):
<?xml version="1.0" encoding="UTF-8"?>
...
<title>Server error!</title>
 Export script failed (HTTP 500). Check response above for PHP errors.
##[error]Process completed with exit code 1.
```

`Export`, `Upload` and `Import` = `skipped`. 0 of 8 databases, third day running.

The 500 is **not** a property of the file, and this is the part worth keeping:

| evidence | value |
|---|---|
| `scripts/db_export_runner.php` last change | `cac85a330`, 2026-12-22T16:08:25Z — nothing since |
| ping OK, same bytes | run `51532448291`, 2026-12-24 07:05:10Z (`db-sync` proceed path) |
| ping 500, same bytes | run `51578287291`, 2026-12-24 11:53:27Z |
| same host, already retried 4x with backoff | the *import permission probe*, two steps earlier, `PROBE_RETRY_DELAY` |

So one step in this job treats the shared host as flaky and the very next one
treats it as infallible. The verify step was a bare `curl` that lumped `000`,
`403` and `5xx` together and exited on the first one.

**Fix:** a Python retry loop, 5 attempts, `20 s x attempt` backoff, `200` +
`ping=true` is the only pass, **`403` stays fatal on attempt 1** (a token
mismatch cannot heal), and a total failure prints every observed HTTP code.

## Defect 2 — the report of a run that exported nothing

Same run, `always()` Summary step:

```
| **Databases** | 6/8 exported cleanly |
##[error]db-sync: 6/8 databases exported cleanly; a partial sync is a failure, not a green run
##[error]db-sync: ejaguiar1_stocks: table list failed: HTTP Error 500: Internal Server Error
##[error]db-sync: ejaguiar1_tvmoviestrailers: table list failed: HTTP Error 500: Internal Server Error
```

The export step was **skipped** — it wrote nothing. The summary is reading
`/tmp/db_sync_status.json`, and this is a self-hosted reused runner: `Reset
reused runner workspace` only resets `$GITHUB_WORKSPACE`, never `/tmp`. Worse,
`Upload dumps to torontoevent.net via FTP` globs `/tmp/db_sync/*.b64gz`, so a
database that fails today could be mirrored from an older dump while the run
reports a fresh, partial sync.

**Fix:** `rm -rf /tmp/db_sync` and `rm -f /tmp/db_sync_status.json` before
`mkdir -p /tmp/db_sync`.

## Verification

`tests/test_db_sync_verify_retry.py`, 6 cases, executing the real embedded block
against a scripted `urlopen` (same harness style as
`tests/test_db_sync_export_budget.py`; no PyYAML).

RED on `main` — 6 failed:

```
FAILED ...::test_transient_500_is_retried_and_the_run_continues - AssertionError: the verify step is no longer a retrying python block (single curl again?)
FAILED ...::test_a_persistent_500_still_fails_the_run_and_lists_every_code
FAILED ...::test_transport_failure_is_retried_too
FAILED ...::test_403_is_fatal_on_the_first_attempt
FAILED ...::test_200_without_ping_is_not_a_pass
FAILED ...::test_export_step_clears_the_previous_runs_artefacts_first - ValueError: substring not found
```

GREEN — `6 passed`, and in CI: run `51580395705` = **success** (3 shards +
coverage ratchet). The six cases really executed: junit artifact `17765068537`
lists `tests.test_db_sync_verify_retry::test_transient_500_is_retried_and_the_run_continues`
and the other five, 0 failures.

## Live run on the branch — run `51582042509` (12:09:54Z)

Dispatched to see whether the abort is gone. Steps 9-11 = **success**.

- `attempt 1/5: HTTP 200, 67 bytes` — ping passed first try; the retry was not
  needed this time.
- **The export finally wrote dumps**: 6 of 8 in 89 s via #2604's whole-dump path
  (`events` 15.0 MB, `favcreators` 159.6 MB, `memc` 13.7 MB, `sportsbet` 27.9 MB
  of SQL). First export since 2026-12-22 — **#2604 verified in production.**

And two new findings, recorded not fixed:

**a) `stocks` + `tvmoviestrailers` are a deterministic 500.** Three attempts
each, both databases, against the export endpoint:
`list attempt 1/2/3 failed: HTTP Error 500`. The 2 GB ceiling is not enough for
them; real per-table PHP support is the only way they fit. This is the same
"table list failed" pair that appeared in the 11:46 summary's status file.

**b) `/tmp` does not survive *within* one job on this runner.** The import step
listed the dumps (including `ejaguiar1_favcreators.b64gz (25589 KB)`), imported
two, then:

```
FileNotFoundError: [Errno 2] No such file or directory: '/tmp/db_sync/ejaguiar1_favcreators.b64gz'
```

~7 s after the listing, on a file FTP had just uploaded. The same job's Summary
then reported `db-sync did not record an export status` for a status file the
export step wrote minutes earlier with no `could not write` warning. So the
`/tmp` handoff is not durable inside a job either; the export→upload→import path
needs a workflow artifact (or `$RUNNER_TEMP`) instead of `/tmp`. `/tmp/db_sync`
is referenced by this workflow only, so the leading hypothesis is a deleter on
the shared `gx10` runner host — not yet named.

## Not done

- **No merge.** #2607 is my own unrequested PR; the owner decides.
- #2605, #2606 untouched (other seat).
- The `/tmp` durability defect and the `stocks`/`tvmoviestrailers` fatal are
  recorded here and in a PR comment, not fixed: both are larger than this unit.
- `@set_time_limit(120)` at line 86 of the export runner still resets the
  header's 600 s inside the per-database loop, so the real server budget per DB
  is 120 s. Unchanged from T315.

## Also recorded

Comment with the same measured table posted on the repo's only open issue,
**#2576** (`[CI] GitHub Actions failure digest`), against its
`DB Sync: findtorontoevents.ca -> torontoevent.net` entry — so the two
outstanding defects stay visible without this PR:
`https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/issues/2576#issuecomment-8032542858`.

The stale open queue in my task brief (#2082, #2080, #2079, #2078, #1824,
#1984, #1972, #1966, #1931, #1917, #1843) is stale: `gh issue list --state open`
returns **one** issue, #2576. Other seats closed them during the day.

## Post-merge — the retry was exercised by a real 500, on `main`

The owner merged #2607 at **2026-12-24 12:11:33Z** (`a39d5a729`), and `db-sync-to-mirror`
was dispatched on that sha 11 s later: run **`51582338955`**, head `a39d5a729`.

It hit the host 500 again — and this is the first time that failure is legible:

```
 Verifying export script is accessible...
  attempt 1/5: HTTP 500, 695 bytes
  non-JSON body head: <!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.01//EN" ... <title>500 Internal Server Error</title>
  attempt 2/5: HTTP 500, 695 bytes
  attempt 3/5: HTTP 500, 695 bytes
  attempt 4/5: HTTP 500, 695 bytes
  attempt 5/5: HTTP 500, 695 bytes
##[error]The export script never returned valid JSON in 5 attempts (HTTP codes: [500, 500, 500, 500, 500]).
Nothing was exported. An HTTP 500 carrying the host's generic 'Server error!' page means the shared host could not
run PHP at all - check that the site serves other .php pages, then re-dispatch.
```

So the merged version does exactly what it was built to do: retried 5x over ~200 s
(20/40/60/80 s backoff), failed loud rather than silently, and named the codes and the
cause instead of "check response above for PHP errors".

Two things this measurement adds, both honest limitations:

- **The host flaps on a scale the retry does not cover.** 12:09:54Z run `51582042509`
  pinged fine (`attempt 1/5: HTTP 200, 67 bytes`); 12:11:44Z run `51582338955` 500'd five
  times. ~200 s of retry covers a blip, not a minutes-long outage. A longer window (or a
  re-dispatch later) is the only way to ride it out; the fixed window is what keeps a
  genuinely broken deploy from hanging the job.
- **The 500 body changed** — earlier runs got the cPanel XHTML `Server error!` page,
  this one got an Apache `500 Internal Server Error` (695 bytes). Two different upstream
  failures are being reported as one code, which is why the message now names the body
  rather than asserting a single cause.

State of the fix, in the vocabulary of the four states: **merged ✓, executed ✓,
validated ✗** — the abort is now reported accurately instead of being lost, but the sync
still mirrors nothing (0 of 8 databases in this run) until the host serves PHP again and
`stocks` / `tvmoviestrailers` fit the ceiling.
