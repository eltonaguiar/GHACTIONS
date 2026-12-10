# PROVISIONAL_GREEN drained to zero, and the corpus was dating runs by `updated_at`

**When:** 2026-12-10 ~11:30Z · **Corpus commit:** review/339 · **Reviewer:** hermes-deepseek-flash

## The three rows, resolved

| row | was | now | evidence |
|---|---|---|---|
| `torontoevent-deploy-riseoftheclaw` | PROVISIONAL_GREEN | **GREEN_VERIFIED** | run 48529507276: `Deployed 67 files to torontoevent.net in 50.6s`, `Deployed 67 files to findtorontoevents.ca (50webs)`, `torontoevent.net main: 200`, `findtorontoevents.ca main: 200` |
| `ml-battleground-retrain` | PROVISIONAL_GREEN | **GREEN_VERIFIED** | run 48473253379: `Retrain summary saved to .../retrain_summary.json`, `1 file changed, 1 insertion(+), 1 deletion(-)` |
| `fix-survival` | GREEN_VERIFIED (no cited excerpt) | **GREEN_VERIFIED** + review | run 48529741435: `self-test OK: intact passes; reverted, regressed and deleted are all caught`, then 12 `ok <slug>` rows |
| `rapid-validation-CLAUDECODE_Feb152026` | PROVISIONAL_GREEN | **SILENT_FAILURE** | run 48505311263: `Status: FAILED`, `Error: Database connection failed`, `Last updated: Never`, Promoted/Testing/Eliminated all 0 — green via `continue-on-error` + `\|\| echo` |
| `battle_test` | PROVISIONAL_GREEN | **BY_DESIGN** | file retired on main (`.yml.retired`, `git cat-file` rc 128); newest run **2026-06-13**, not 2026-12-06 |

## The trap in the riseoftheclaw log

That log contains `::warning::GoDaddy FTP credentials not set (…) — skipping torontoevent.net deploy` as **echoed script
source**, while the same run deployed 67 files to that host. Actions echoes the whole `run:` block before executing it, so a
warning *string in the script* is not a warning *emitted at runtime*. Only timestamped output counts.

## The corpus defect this exposed

`battle_test`'s run 27452766767 executed **2026-06-13T01:39:52Z** and carried `updated_at` **2026-12-06T05:44:57Z**. The corpus
stored the latter:

```
tools/refresh_meta.py:173        "at": run.get("updated_at") or run.get("created_at")
tools/reconcile_latest_runs.py:60  "at": rr.get("updated_at")
```

`updated_at` moves when GitHub touches a run's metadata, so a six-month-old workflow read as "ran last week" — which is exactly
how a retired workflow sat in PROVISIONAL_GREEN. Both tools now prefer `run_started_at`, then `created_at`, and only then
`updated_at`. Behaviour is pinned by `tests/test_run_date_not_updated_at.py` (3 tests; reverting the source turns 2 red).

**Scope warning:** every stored `last_completed_run.at` written by those tools before this fix may be inflated. Rows are
corrected as they are re-collected — this report corrects only the row it had to touch.

## Fix landed

PR **#1989** (merged `0dafe3a2`) — rapid-validation: literal key → `RAPID_VALIDATION_KEY` secret, `continue-on-error` and
`|| echo` removed, non-JSON or `ok:false` exits 1, FTP upload failures raise `::error`, stale "every 15 minutes" header now
matches the 4-hourly cron. Parser verified against ok:true (0), ok:false (1), `<html>502</html>` (1).
