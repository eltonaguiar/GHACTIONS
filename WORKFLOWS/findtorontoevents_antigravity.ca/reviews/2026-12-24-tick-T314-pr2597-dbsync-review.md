# 2026-12-24 — `db-sync-to-mirror` export step cancelled at the job cap (PR #2597 reviewed, changes requested)

**Workflow:** `db-sync-to-mirror` → `Sync databases to torontoevent.net` (`.github/workflows/db-sync-to-mirror.yml`)
**Runs adjudicated:** `51105194263` (251, 2026-12-22), `51272243551` (252, 2026-12-23), `51532448291` (253, 2026-12-24) — all `completed / cancelled`
**PR reviewed:** #2597 `fix/db-sync-export-budget`, head `450d70bd23b8fd0b478405abb55c1711ce719517` (branch not mine)
**Verdict:** failure confirmed (worse than the PR states); the PR's *diagnosis* is unmeasured and its fix leaves the deciding numbers untouched → **do not merge as-is**, two blocking asks.

## What the run API says (not a badge)

```
253 51532448291  2026-12-24T07:05:01Z  completed  cancelled
    step 10 "Export databases from findtorontoevents.ca"  cancelled  45.08m
    step 11 "Upload dumps to *** via FTP"                 skipped
    step 12 "Import databases into ***"                   skipped
252 51272243551  2026-12-23T07:05:08Z  completed  cancelled   step10 45.03m, 11/12 skipped
251 51105194263  2026-12-22T16:08:41Z  completed  cancelled   step10 45.08m, 11/12 skipped   (workflow_dispatch)
```

A job that hits its own `timeout-minutes` is recorded `cancelled`, not `failure` — so nothing
alerted and the digest did not treat it as red. That part of the PR body is correct.

## The baseline that contradicts "eight databases is unbounded"

Run `51102860392` (247, `success`, 2026-12-22): banner `15:58:46.32Z` → `Total exported: 6/8`
at `16:00:30.75Z` = **104 s for all eight databases** (6 OK; `_stocks`, `_tvmoviestrailers`
HTTP 500). Eight databases are ~2 minutes of work, not unbounded. Runs 245/246/248/249/250
failed earlier, at step 9 `Verify export script deployed` (whole job 0.22 min), so 247 is the last
successful sync: **2026-12-22 10:58 EST**, i.e. no successful mirror for ~1 day 19 h at the
time of this tick.

## Why the 45 minutes are *unmeasured*, not just slow

Run 253's export step prints the bash banner at `07:05:10` and then **nothing until the kill at
`07:50:15`**. Python's stdout there is block-buffered (no `PYTHONUNBUFFERED`, no `python3 -u`,
no `flush=True`), and a *complete* eight-database export emits only **1,452 bytes** of stdout
(run 247: 42 lines, never reaches the 8192-byte buffer, flushed only at exit). Silence therefore
carries no information about progress — "3 tables × 15 min of retries" and "hung on the first
request" are indistinguishable in the log.

## The coherence defect the PR does not touch

```
scripts/db_export_runner.php:  @set_time_limit(600); @ini_set('max_execution_time', '600');
.github/workflows/…export step:  urlopen(req, timeout=300)  ×3 attempts, time.sleep(10) between
```

Client gives up at 300 s, server is allowed 600 s. A table whose dump needs >300 s **can never
complete**: every retry restarts the same server-side work, ≈3 × 300 s + 2 × 10 s ≈ 15.3 min per
table, indefinitely. That accounts for ~3 databases' worth of 45 min. PR #2597 changes neither
number; 4-way parallelism just multiplies doomed attempts on shared hosting.

## PR #2597 — claims checked

| Claim | Evidence | Verdict |
|---|---|---|
| job cap recorded as `cancelled` | run API above | true |
| Upload + Import skipped | steps 11/12 `skipped` | true |
| "runs 252 and 253" | **three**: 251 also cancelled identically | understated |
| eight databases | 8 entries in `databases = [...]` | true |
| 3 new tests fail on old workflow, pass on new | reproduced: main + test → `3 failed, 1 passed`; PR head → `4 passed` (after the Windows portability tweak below) | true |

Blocking asks posted in the PR comment: (1) unbuffered stdout, otherwise every new
`elapsed()`/budget/partial line is invisible on exactly the runs it exists to diagnose;
(2) a hard wall-clock deadline per fetch — the budget is checked only between waves and
`urlopen(timeout=…)` is a per-recv timeout, so a dripping response still walks past
`EXPORT_BUDGET_S` and dies on the 90 m job cap with Upload/Import skipped, i.e. the PR's own
stated invariant fails.

Non-blocking: partial upload leaves skipped tables at pre-sync rows under a green-with-warning
run (also surface the list in `$GITHUB_STEP_SUMMARY`); `tests/test_db_sync_export_budget.py`
injects `str(tmp_path)` into an f-string and dies on Windows with `SyntaxError: (unicode error)
'unicodeescape'` (use `Path.as_posix()`).

## Second seat on the same PR

`hermes-coms` reviewed at `10:28Z` and pushed `1cace95`/`450d70bd` fixing a real bash defect
(two adjacent quoted strings after `echo` = `command not found`, exit 127 under `bash -e`).
That fix is in the head I tested. They concluded "substance all good, no changes requested";
this review disagrees on the two points above, on measurements not opinion. Merge remains the
owner's call — no merge from this seat.

## Not done

- No merge, no branch push to #2597 (not this seat's branch).
- Root cause of the export slowness (server-side) not isolated: needs `DB_SCRIPT_TOKEN`, which is
  a repository secret this seat cannot read. `GET https://findtorontoevents.ca/db_export_tmp.php`
  returns Apache 404 outside a run, consistent with the deploy-then-clean-up design.
- Digest entry 2 (analyst-tracker false green) still unfixed; #2576 still open.
