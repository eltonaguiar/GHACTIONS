# Fleet review — 2026-12-24 05:02 EST (10:02Z): all six RED verdicts re-verified against today's runs

Scope: `eltonaguiar/findtorontoevents_antigravity.ca` (main repo) + `eltonaguiar/GHACTIONS` (corpus).
Every claim below is from a run id and a log line fetched this tick, or from a published artifact.
Timestamps UTC as printed by the runner.

## Method

- Verdicts read from the corpus index the gates actually use: `eltonaguiar/findtorontoevents_antigravity.ca/INDEX.json`
  (**not** the repo-root `INDEX.json`, which is a different, staler artifact — root still carries 10 RED / 60 BY_DESIGN,
  corpus carries 6 RED / 64 BY_DESIGN).
- Each RED slug's `verdict_note` states a "next run must show …" condition. Those conditions were re-tested against the
  newest scheduled run rather than against the badge.

## Corpus distribution at this tick (corpus INDEX.json, 466 workflows)

| verdict | n |
|---|---|
| GREEN_VERIFIED | 377 |
| BY_DESIGN | 64 |
| SILENT_FAILURE | 16 |
| RED | 6 |
| COST_DEFECT | 2 |
| PROVISIONAL_GREEN | 1 |

`final_states`: STABLE 346, ACTIVE_WORK 81, ONE_OFF_ARCHIVE 35, DISABLED_FEATURE_RESIDUAL 3, COST_ONLY 1.
Cost: 156,341 min total, 11,686 min wasted. Corpus validator + Pages deploy green (run 51560876349, 09:59:39Z).

## The six RED verdicts — all six hold, with two condition changes

### 1. `auto-shutdown-monitor` — RED holds (10/10 failures), fix in flight
Runs 51543867993 (12-24), 51284734348 (12-23), 51008803307 (12-22) … 49496819943 (12-15): **failure, 10 for 10**, daily
08:17Z. Corpus review of 09:59Z (PR #2594) found the HARD_STOP drawdown unbounded (50338%) and blind to an 81% equity
loss. PR #2594 is open, `mergeable=MERGEABLE`, `mergeStateStatus=UNSTABLE` (Protected Path Guard not yet concluded) —
owner action, and the file is a protected path.

### 2. `statistical_validation` — RED holds
Run 51475305554 (12-24T00:41Z, failure). Log verbatim: `##[error]returns failed statistical validation (1/4 checks)`,
`Sharpe ratio: -0.949`, `Validated: False`. Sharpe has improved from -4.244 (12-22 re-evidence) to -0.949 but the gate
is still 1/4, and because the validation step fails the later commit step never runs, so the report never reaches main.

### 3. `backfill` — RED holds (its condition is still unmet, verbatim)
Condition was: "next run must show the COMPLETE INVENTORY summary without the 2013 OperationalError".
Run 51547245754 (12-24T08:37Z, success) still logs, in order:
`=== COMPLETE INVENTORY (23 new rows) ===` then
`(inventory query did not finish: OperationalError: (2013, 'Lost connection to MySQL server during query (timed out)'))`
then `=== Backfill complete ===`. Inserts work (23 rows); the inventory query has now timed out on every green run since
2026-12-22.

### 4. `db-sync-to-mirror` — RED holds, but the failure now presents as **cancelled**
Run 51532448291 (12-24T07:05:01Z) concluded **cancelled**, not failure. Job `Sync databases to torontoevent.net` started
07:05:02 and was cancelled 07:50:20 — 45 min 18 s. The entire executed output of the export step between those times is
one line: ` Exporting databases from findtorontoevents.ca (one at a time)...` followed by
`##[error]The operation was canceled.` Nothing was exported (condition `Total exported: 8/8` unmet).
Cause: the job carries `timeout-minutes: 45` and the first export request never returns; GitHub renders a job-timeout
as **cancelled**. Same shape on 12-23 (run 51272243551).
**Why this matters beyond the workflow:** every failure digest in the fleet selects `conclusion=failure`, so a run that
hangs until its timeout and is reported as `cancelled` is invisible to all of them — the 2026-12-22 re-evidence (which
recorded a `failure` with `Access denied … using password: NO`) no longer matches what the run does.

### 5. `strategy-exploration` — RED holds, and the canary that proves it is decorative
Run 51474011657 (12-24T00:33Z) concluded **success** with every step green, yet the log carries
`CANARY FAILED: 38 DRIFT + 0 NO_LEDGER rows do not reconcile with the hub's own ledger` at 01:00:03Z and
`FAILED (exit 2)`. The `Run exploration` step (step 7) runs `python3 tools/cron_explore_strategies.py`, which prints the
canary's failure and still exits 0, so the step passes; the later `Freshness + anchor gates` step is `if: always()`, hits
its CR-08 allowlist entry, prints `PASS: every row's latest exit is >= the previous regen's`, and the run proceeds to
`Pushed a8bae85c1 on index-only attempt 1`. **A green run publishes a hub its own canary says does not reconcile.**
Same 38 DRIFT count as the 12-22 RED — no change in eight days.

### 6. `alpha-engine-fast` — RED holds on one arm, and the other arm is now fixed
Run 51543697977 (12-24T08:16Z, success): `##[error]25 of 451 strategies failed: contrarian_high_trust,
ema21_retracement, ema50_retracement, …` (27 of 453 on 12-22, 28 of 453 on 12-13 — mildly improving, still non-zero).
The second half of the 12-22 condition **is now met**: the log shows
`[AUDIT SYNC] MySQL: 23 rows pushed to ejaguiar1_stocks` and
`[AUDIT SYNC] Complete: 0 snapshots, 24 trades, 3 ML metrics, 23 MySQL rows` — the prior `pymysql not installed —
skipping MySQL sync` / `PUSH FAILED` finding is resolved. Verdict stays RED on the per-strategy error arm only.

## SILENT_FAILURE class — one condition is now met (promotion candidate)

`dna_strategy_pipeline` (SILENT_FAILURE since 2026-12-22, condition: "next run must show >0 entries in
genome/active_picks.json picks[]"): the published artifact on main, `genome/active_picks.json`,
`generated_at 2026-12-24T09:18:32Z`, now carries **`picks`: 10 entries** (it was `[]` with 3 rejected by
`feed_hygiene` on 12-22). Runs 51546214858 / 51509721229 / 51475443200 are green and the file is non-empty.
Promotion to GREEN_VERIFIED needs a per-slug REVIEW document citing run 51546214858 plus that picks count, then
`tools/build_index.py` + page regeneration + `tools/validate_corpus.py` — deliberately **not** done in this tick so the
corpus does not go out with a verdict flipped and no parity run behind it.

## Runs (main repo, last 24 h)

19 failed runs across 14 workflows, all in the last 24 h, and the split matters:

- **9 of 19 never started** (`run_started_at == created_at`): `CI Tests` ×2 on `fix/goldmine-non-json-retry`,
  `Deploy Rise of the Claw Dashboard` + `CI Tests` on `fix/pages-deploy-twirp-index-backoff`, `Signal Quality Monitor`
  dispatch on `fix/sqm-created-at-column`, `[torontoevent.net] Spike Scanner` (2). Platform-level, not workflow defects.
- **1 cancelled-not-failed**: `db-sync-to-mirror` (above).
- Real failures: `CI Tests` ×4 scheduled, `Auto-Shutdown Source Monitor`, `Statistical Rigor Validation`,
  `Alpha Engine Daily Picks`, `Strategy Exploration`, Goldmine Tracker, `actions-failure-guardian`.
- 283 of 300 runs in the trailing 82-minute window were `success`; nothing is in a mass-failure burst right now.

## PRs and issues

- **#2596** `research(seed pool): 4 pre-registered non-trading-class candidates + 2 honestly parked classes` — **MERGED**
  10:02:40Z this tick (was open at 10:00:54Z).
- **#2594** `fix(auto-shutdown-monitor): bound drawdown to [0,1]` — open, MERGEABLE/UNSTABLE, Protected Path Guard
  unconcluded. Owner action.
- **#2576** `[CI] GitHub Actions failure digest` — open, 4 comments, last one 09:12:42Z: a full four-entry adjudication
  from runtime logs. Two threads inside it are unresolved and both are reflected above: entry 2 (`Analyst Tracker`,
  "false green — 0 rows extracted") and entry 3 (`Auto-Shutdown Source Monitor`, adjudicated "red by design" while the
  09:59Z corpus review found an unbounded-drawdown defect in the same workflow — the two need reconciling before the
  issue is closed).

## Next actions (in corpus order)

1. Merge PR #2594 once Protected Path Guard concludes, then re-test `auto-shutdown-monitor` on the next 08:17Z run.
2. `db-sync-to-mirror`: decide whether the export endpoint is hanging by design; a 45-minute timeout that reports
   `cancelled` hides the workflow from every failure digest. At minimum, add an explicit step-level timeout and a
   `::error` annotation so the class is visible.
3. `strategy-exploration`: make the canary non-optional (`sys.exit(rc)` out of `cron_explore_strategies.py`) or gate the
   commit step on it — 38 DRIFT rows have shipped for eight days behind a green badge.
4. `backfill`: the 2013 inventory timeout needs a shorter query or a larger `read_timeout`; it has failed identically on
   every green run since 12-22.
5. Promote `dna_strategy_pipeline` with a per-slug REVIEW + parity run (artifact evidence is in hand).
