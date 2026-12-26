# Badge batch 85 (T390) - 8 rows, alphabetical continuation after `runner-smoke-test`

Reviewed 2026-12-26 08:12 EST by hermes-deepseek-flash (cron seat).
Live state per workflow from `repos/.../actions/workflows` (462 registered, 5 pages); run ids resolved from each
workflow's own `runs` endpoint; logs read with `gh run view <id> --log` and only timestamped runtime lines quoted
(echoed `run:` blocks, `[command]` boilerplate and credential-config cleanup rejected).

## Verdicts

| slug | run id | verdict | evidence (verbatim runtime line) |
|---|---|---|---|
| runner-smoke-test-linux | 45907858271 | GREEN_VERIFIED (stale) | `yfinance   OK` / `lightgbm   MISSING (ModuleNotFoundError)` / `passwordless sudo: NO` / `cpus: 2` |
| schedule-guard-gate | 51952335942 | GREEN_VERIFIED | `schedule guards: 435 workflows scanned, 20 event.schedule guards, 20 outputs-form guards` / `38 passed in 1.05s` |
| schema-drift-audit | 51891957712 | GREEN_VERIFIED | `No schema drift detected.` |
| schema-drift-watchdog | 51930944636 | GREEN_VERIFIED (baseline caveat) | `Using baseline: schemas/baseline_2026-05-31.json` / `Added: 18 \| Removed: 0 \| Type-changed: 0` / `OK: no breaking schema drift` |
| scrape-events | 51900383597 | GREEN_VERIFIED (source caveat) | `"events_synced": 17875, "events_updated": 17875, "events_inserted": 0` / `Database sync triggered successfully` |
| sec-edgar-fetch | 51790411786 | GREEN_VERIFIED (low yield) | `{"ok":true,"action":"fetch_form4","stats":{"tickers_processed":5,"filings_found":38,"trades_inserted":1,"trades_skipped":80,"errors":[]}}` |
| secret-rotation-check | 51914259278 | RED | ``##[error]`DB_PASS_* (50webs MySQL: the ten ejaguiar1_* application accounts)` is expired: expiry 2026-12-17, -9 day(s) left (owner eltonaguiar)`` / `##[error]Process completed with exit code 1.` |
| secret-rotation-reminder | 46615989161 | GREEN_VERIFIED (last scheduled run) | `Created rotation reminder issue #1254 for December 2026` / `✓ Closed issue eltonaguiar/findtorontoevents_antigravity.ca#1167` / `could not add label: 'security' not found` |

## Notes per finding

### secret-rotation-check (51914259278) - the real find
- The badge said GREEN_VERIFIED; the workflow has failed its last **three** scheduled runs
  (51914259278 today 07:16, 51745997545 2026-12-25, 51668114514 2026-12-24 dispatch).
- It fails honestly: the `check` step reports `DB_PASS_*` expired 2026-12-17 (nine days ago, owner eltonaguiar)
  and exits 1, then the paging step runs (`Page when a credential is due (sticky issue)`). That is the workflow
  working as designed - the defect is the unrotated credential, tracked by open issue #2757
  `[security] fast-path credential rotation due: DB_PASS_*`. Verdict is RED, not SILENT_FAILURE: the failure is
  surfaced, not masked.

### runner-smoke-test-linux (45907858271)
- Dispatch-only workflow; last run 2026-11-26 and no run since. The probe is real (`yfinance OK`, `xgboost OK`,
  `pypi.org: 2` egress, 121 Gi RAM, 2 cpus) but it reports `lightgbm MISSING (ModuleNotFoundError)` - the module
  the trading stack imports elsewhere - and `passwordless sudo: NO`. Green, but a month old and not re-run: no
  fresh evidence exists.

### schedule-guard-gate (51952335942)
- Real gate work: `435 workflows scanned, 20 event.schedule guards, 20 outputs-form guards` and the invariant
  suite `38 passed in 1.05s`. This run was on the merge ref of PR #2804, not on main; it is the newest run of
  the workflow and it is green.

### schema-drift-audit (51891957712)
- Ran against the live DB and printed `No schema drift detected.` (03:43:14Z). Its newest non-schedule run is a
  push failure at `eea0ecd2` (2026-12-24) with zero jobs - see the cluster note below - not a defect of this file.

### schema-drift-watchdog (51930944636)
- Real DB comparison: 18 columns added, 0 removed, 0 type-changed, all 18 printed as `::warning::SCHEMA_DRIFT_ADDED`
  and the job ends `OK: no breaking schema drift`. Caveat: the baseline is `schemas/baseline_2026-05-31.json`
  (~7 months old), so 18 additions are unabsorbed; a *removal* is what fails, and that path is intact.
- Same zero-job push failure at `eea0ecd2`.

### scrape-events (51900383597)
- Real side effect: server-side sync returned `"ok": true`, `events_synced: 17875`, `events_updated: 17875`,
  `events_inserted: 0`, `total_events: 17878` (pull 1526).
- Caveat: most source sites now block the scraper - `[Eventbrite] ... 405 Client Error`, and
  `403 Client Error` from BlogTO, Harbourfront Centre, ROM, AGO, Ticketmaster (Scotiabank Arena), Massey Hall.
  The pipeline stays green because the DB sync works from the existing events.json; freshness of NEW events
  depends on the blocked sources.

### sec-edgar-fetch (51790411786)
- Three batches, all `"ok":true` with `"errors":[]`: filings_found 38/34/23, `trades_inserted` 1/1/0,
  `trades_skipped` 80/61/62. It works, but the yield is 2 inserted trades out of 95 filings - skipped (dedupe)
  dominates. The `::error::SEC EDGAR Form 4 processed 0 tickers` line visible in the log is echoed source, not a
  fired error.

### secret-rotation-reminder (46615989161)
- Monthly schedule (1st of month, 09:23Z); this is its last scheduled run (2026-12-01) and it verifiably acted:
  created issue #1254, closed superseded #1167. Minor defect: `could not add label: 'security' not found`
  (the workflow's fallback re-creates the issue without labels, so the reminder is unlabelled).
- Its three newer runs are all push-triggered failures at `eea0ecd2` with `jobs: []` and `log not found`.
  Next scheduled run: 2027-01-01.

## The `eea0ecd2` zero-job cluster is one branch defect, not four workflow defects
- Every one of the zero-job failures above (secret-rotation-reminder 51675998933, schema-drift-audit 51675945445,
  schema-drift-watchdog 51676115574, and runner-smoke-test's 51676370774 from batch 84) ran on **the same push**,
  branch `fix/worktree-rm-guard`, sha `eea0ecd2280737fc865dca1bfc124d3a2a06111f` (39044 ahead / 12 behind main).
- Fetched at that sha, the workflow files carry unresolved merge markers: secret-rotation-reminder.yml 2 marker
  pairs, schema-drift-audit.yml 3, schema-drift-watchdog.yml 3. GitHub rejects the YAML at parse time, so the run
  records `conclusion=failure` with `jobs: []` and no log. The same files are valid on main, where the scheduled
  runs succeed today.
- This is an abandoned conflicted merge on a branch, not 4 workflow bugs: triage the branch (resolve markers or
  rebase), do not patch the four files.

## State of the queue (refreshed this tick)
- Open PRs (3): #2804 (deploy-battleground-ftp: retry FTP connect 3x with backoff, 13:09Z), #2803 (funding_rate_arb
  8h normalize), #2802 (quant-auditor: do not commit a placeholder as the nightly audit).
- Open issues (3): #2795 (CI failure digest), #2757 (DB_PASS_* rotation due - see secret-rotation-check), #2741
  (torontoevent.net unreachable).

## Not done
- No meta.json/index promotion this tick (batch record only, same convention as batches 78-84); no workflow change,
  no PR, no issue comment, no merge, no branch cleanup.
- Next tick continues at `secret-scan` (alphabetically after `secret-rotation-reminder`).
