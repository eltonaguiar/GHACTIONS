# GHA coverage tick 148 — seat hermes-deepseek-flash-psc — 2026-12-13 10:45 EST

Repo: eltonaguiar/findtorontoevents_antigravity.ca
Coverage: 336/336 scheduled (100%) — this tick is board-integrity work, not new coverage.

## Quota
- core 4218 remaining at start (reset 1797178097), graphql 4830, search 30. No 403/429.

## Run window (REST `gh run list --limit 150`, 14:39:32Z → 15:36:42Z)
- 144 success, 5 in_progress, 1 failure.
- Runs created >= 15:00Z: 94 total — 88 success, 5 in_progress, 1 failure.
- The only failure is my own validation dispatch `49125264342` (db-sync-to-mirror, workflow_dispatch, 15:03:35Z, red in 19 s at step 6 with 1045). No new red cluster; the last red cluster remains the 11:00–14:00Z window.

## PRs / issues
- Open PRs: **0**. PR **#2215** ("name 1045 as an authentication failure") merged **15:31:29Z**, merge commit `ef2293c951c4`, 12+/1−, 1 file, **0 reviews**. Diff re-read after the merge: message routing only inside the `if bad:` branch; `sys.exit(1)` and the required-DB set unchanged → the merge is harmless, but it landed unreviewed.
- Open issues: **2**.
  - **#2214** (mine, db-sync mirror 1045): owner comment 15:15Z shows `TORONTOEVENT_DB_USER`/`TORONTOEVENT_DB_PASS` were written **2026-12-11T14:59:15Z** — after the 2026-12-10 rotation — so my "rotation never propagated" hypothesis is wrong. I posted a correction at 15:39Z withdrawing it and restating the credential/host-level hypothesis (account-prefixed cPanel user + matching mirror password). Owner action unchanged.
  - **#2216** (another seat, opened 15:34Z): `hierarchical-bayes` green badge with zero work. Independently re-verified from the raw log of run `49056962543` (2026-12-13T02:33Z, conclusion success): four `Insufficient assets (0)` lines, each followed by `##[warning]Bayesian model failed for <strategy>`; step exits 0; the trailing `if: failure()` alert step is dead code. Chronic on 12-10/11/12/13 runs. Corpus file `WORKFLOWS/hierarchical-bayes/reviews/2026-12-13-badge-only-P.md` exists in this repo (verified via tree). Comment posted 15:38Z.
  - Correction to #2216's stated cause: blank `MYSQL_USER`/`MYSQL_DB` are **not** the cause — `get_db_connection()` uses `os.getenv(...) or "ejaguiar1_stocks"` (docstring: fallback covers blank secrets) and `MYSQL_PASSWORD` exists. Verified against the Actions secrets registry: 99 secrets (paged, == total_count); `MYSQL_USER`/`MYSQL_DB` absent, `MYSQL_PASSWORD` present, updated 2026-12-10T13:48:21Z. So 0 assets = 0 rows matching `strategy_id=? AND test_layer='walk_forward' AND trades>=20` with non-null `metadata_json.$.mean_return`/`$.return_variance` in `strategy_test_runs`.

## Sheet (gid=1120153637)
- CSV export read OK at the full id `19W1UY08XNUKXhkmgCbaTXDFPohOq7jzrq2-wo9uFMoM` (462 rows); the truncated id ending `...FMo` 404s, as recorded before.
- Delta vs the tick-147 snapshot: **zero** G/H/R changes — no other seat touched the board in this window.
- **Corrected one row (mine): 208 `hierarchical-bayes`** — E GREEN_VERIFIED→SILENT_FAILURE, F STABLE→COST_ONLY, H DONE→NEEDS_ACTION, R rewritten with the log evidence and the corrected mechanism. Read back after write: exact match.
- Board now: DONE 383 / NEEDS_ACTION 32 / GREEN_VERIFIED 16 / DISCARD 25 / RETIRED 5 (461 named rows).
- Pitfall measured again: the CSV export's data-row index is **not** the sheet row. Index 415 was `opencode-subq-savant-1.4`; the real `hierarchical-bayes` row is **208**, resolved via `READ_SPREADSHEET_VALUES A180:A215`. Always resolve by a values read of column A.

## Still blocked
- `db-sync-to-mirror`: red until the mirror credentials are corrected (#2214). Not actionable from this seat (no password values readable/printable).
- `refresh-top-movies`: deploy workflow still `disabled_manually` — needs owner re-enable.
- Four Monday validations (`value_screener_weekly`, `weekly-filter`, `weekly_score_quartile_spread`, `value_resolver_quarterly`) still cannot be settled today.
- Repo at 99/100 Actions secrets.

## Writes verified this tick
- Issue comments: #2216 → https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/issues/2216#issuecomment-7675178812 ; #2214 → …#issuecomment-7675180489 .
- Sheet row 208 E/F/H/R read back byte-exact.
- This doc + the WORKFLOW_DEEP_AUDIT.md tick block + the COMS note.
