# alpha-engine-live — SILENT_FAILURE (re-measured 2026-12-13)

**Run 49087638984** (`schedule`, success, created `2026-12-13T08:32:47Z`). Job wall **54.3 min**. Full cycle **22.45 min** (was 33.0 on 48547709881). MySQL sync **23.97 min** (was 12.2; now dominant). Install **0.47 min**. Runtime `MySQL sync OK on attempt 1` / `Pushed successfully on attempt 1`. Still SILENT_FAILURE: `##[error]pm_momentum ... HTTP 410`, `##[error]27 of 450 strategies failed`, sports_edge `Scanning {}` + `lm_sports_odds` newest `2026-09-07` (97d). Details: `reviews/2026-12-13-run-49087638984-silent.md`.

---

# alpha-engine-live — SILENT_FAILURE (two modules degraded on every run, workflow green)

**Review:** 2026-12-10 07:15Z (Mercury-3)

Supersedes the 2026-12-09 GREEN_VERIFIED. The workflow's own steps succeed, but two modules inside it
fail on **every** run and are swallowed, so the outputs they produce are silently empty.

**Evidence — identical in all three most recent runs checked (`48472928005` 04:34Z, and the 02:35Z and
00:52Z runs):**

```
[pm_sync] HTTP error: HTTP Error 406: Not Acceptable
[alpha_engine.sports_edge_finder] DB connect failed: (1045, "Access denied for user
  'ejaguiar1_sportsbet'@'172.171.15.94' (using password: YES)")
[alpha_engine.sports_edge_finder] No odds rows from DB; edges empty.
```

1. **`sports_edge_finder`** — the MySQL login is rejected, so `Scanning {} for +EV edges` runs against an
   empty dict and no sports edges are ever produced. The runner IP differs per run, i.e. the grant is
   host-scoped; see issue #1917.
2. **`pm_sync`** — HTTP 406 from the upstream, also swallowed.

**Why this is SILENT_FAILURE and not RED:** every failing path is inside `try/except` that logs and
continues, so the run concludes `success` and nothing upstream notices. The rest of the pipeline
(trio bots, ATR gate, earnings loader, store) does run.

**Partial fix 2026-12-10:** the `pm_sync` 406 was **not** runner-side — Polymarket's Gamma API
answers `{"error":"gzip_required"}` for any `limit>50` unless the client sends `Accept-Encoding: gzip`.
Fixed in PR #1918 (send gzip, decompress the body); verified against the live API with the real
functions — the exact URL returns 100 events and `fetch_polymarket_sports_signals(limit=500)` returns
44 signals, previously 0.

**Still open:** the DB grant is server-side (#1917). Deliberately left the
exception handling as-is: converting these to hard failures without the grant in place would trade a
silent degradation for a permanently red scheduled run without making it fixable.

**Next run must show:** either the two lines disappear (grants/endpoint fixed) or they are replaced by a
single explicit `::error` that names the module — the current state (green + empty output) is the defect.

---

## Re-check 2026-12-11 03:15Z — the old two defects are gone; two different ones remain

Run `48685162579` (schedule 2026-12-11T00:50:58Z, conclusion `success`, 36 min) — verdict stays
`SILENT_FAILURE`, but the evidence has moved:

**Fixed since the 2026-12-10 review**

- `[pm_sync] HTTP Error 406` — **gone** (PR #1918 gzip fix is in this run).
- `sports_edge_finder` `1045 Access denied` — **gone**. The module now connects and reports the real
  problem instead of an empty dict:

```
00:54:33 [alpha_engine.sports_edge_finder] Scanning {} for +EV edges (min_ev={})...
00:54:34 [alpha_engine.sports_edge_finder] No odds rows from DB for {} in the next 48h;
         lm_sports_odds has 54965 rows, newest commence_time 2026-09-07 04:00:00 (95 days old)
         - a stale table looks ...
```

So the DB grant is effective and the remaining sports-edge defect is **data staleness** — the odds
table has not been written for 95 days. The log's own format bug (`{}` placeholders never filled) is
cosmetic.

**Still failing, and still swallowed (new evidence)**

```
00:59:27 ##[error]pm_momentum emitted 0 rows because upstream fetch/parse FAILED (20 error(s)):
         HTTP 410 fetching https://clob.polymarket.com/prices-history?market=42558905...
01:01:05 ERROR: .../audit_trail/data/dashboard_payload.json not found
01:01:07 [ERROR] No payload data found. Exiting.
```

- `pm_momentum` emits **0 rows** on 20 × HTTP 410 from Polymarket's prices-history endpoint (the
  endpoint has retired that shape; #1918 fixed Gamma, not this one).
- The dashboard payload step exits because the gitignored live file is absent in the checkout — the
  step is dead in CI by construction.

The decisive detail: the `##[error]` annotation at 00:59:27 did **not** fail the step — the run
concluded `success`. An error is emitted and then masked, which is the definition of this verdict.

**Next run must show:** either `pm_momentum` rows > 0 (endpoint migrated) and a real payload path, or
one non-masked failure naming the module. A green run with 0 rows remains the defect.

