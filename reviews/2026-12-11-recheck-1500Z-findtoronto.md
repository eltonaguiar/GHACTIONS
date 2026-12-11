# findtorontoevents_antigravity.ca — recheck 2026-12-11T15:00Z

Scope: `eltonaguiar/findtorontoevents_antigravity.ca` only (the four-repo sweep was
earlier today at 14:25Z, see `2026-12-11-recheck-1425Z-four-repos.md`).

Method: `gh run list --limit 400`, keep each workflow's **latest** run.
149 workflows observed → this is "what is red right now", not a history dump.

## Headline

| Metric | Value |
|---|---|
| Open PRs | **0** (PR #2162 merged 14:52:31Z) |
| Open issues | 3 — #2164 (new, blocker), #2163 (peer-filed analyst defect), #1843 (living digest) |
| Workflows not green on latest run | **4 of 149** |
| Persistently red scheduled workflows | **1** — `[torontoevent.net] Rapid Validation Engine` |

## The 4 non-green workflows

| Workflow | Latest | Classification | Action |
|---|---|---|---|
| `Analyst Tracker  Top 20 Crypto Analysts` | failure 14:34Z | Real defect, correctly surfaced | Issue #2163 (peer) + comment on #1966 |
| `[torontoevent.net] Rapid Validation Engine` | failure 14:00Z | Owner-blocked credential regression | **Issue #2164** |
| `Continuous Improvement Monitor` | cancelled 14:20Z | Concurrency churn | None |
| `Quant Auditor (fast PR check)` | failure 13:43Z | `pull_request` run on closed branch | None |

## Work done this pass

- **PR #2162 merged** (`dd461b94a13`). `alpha_engine/novel_strategies.py`: `_pick_frame()`
  replaces `data.get("BTC-USD") or data.get("BTCUSDT")`, which raised
  "truth value of a DataFrame is ambiguous" in 4 places and killed `vrp_signal`,
  `stablecoin_flow_onchain` and `correlation_breakout` in the 27/452 alpha-engine failures.
  CI: `test (3.12)` success at 14:57Z after the merge was queued, 11 other checks green.
- **Issue #2164 filed**: torontoevent.net DB credential blocker, with the exact 1045 error,
  the secret rotation timestamps, and proof the placeholder is not in the repo.
- **Issue #1966 commented** with the re-audit table and the resolved-vs-open defect classes.

## Root cause 1 — Analyst Tracker (not a regression)

`6bfc9f2d175` (PR #2144, 13:34Z) added `predictions/check_export_stubs.py` to the hourly
`validate-prices` job. Every prior run today (09:34 → 13:33Z) was green because the guard
did not exist. The 14:34Z run is the first honest evaluation.

The guard is right. `total_analysts` in `predictions/data/analyst_leaderboard.json` has been
**0 since 2026-03-26** (`a9bac47f0b0`); today's 12:37/12:40/13:03/13:17/13:35 commits are
re-writes of zeros. Mechanism:

1. `predictions/data/*.db` is gitignored (`.gitignore:59`) → every runner starts with an empty DB.
2. `validate-prices` logs `No active predictions to validate.`
3. `export_analyst_json()` / `export_leaderboard_json()` write that empty DB back over the
   committed JSON, so the repo's exports are permanently zero.
4. The scraper itself is healthy — TradingView pages return 200 in run `48788079546`. It just
   never attributes a prediction to an analyst id, so `get_analyst_leaderboard(min_picks=0)`
   is empty.

Two separate fixes: (a) never overwrite committed exports from an empty runner DB, (b) attribute
scraped predictions to analyst ids. PR #2144's "persist sqlite DB across runs" addresses neither
by itself — the failure run shows no DB restore step before "Run price validation".

## Root cause 2 — Rapid Validation (owner only)

```
Access denied for user 'johndoe'@'132.148.176.163' (using password: YES)
  at /home/od9pbhr321dt/public_html/rapid_validation/api/run_validation.php:66
```

`TORONTOEVENT_DB_USER` and `TORONTOEVENT_DB_PASS` both updated `2026-12-11T12:43:36Z`.
`johndoe` is absent from the repo (`git grep johndoe origin/main -- rapid_validation/` → empty),
so it comes from the secret value that the workflow inlines into `db_config.php` and uploads.
Run `48797706150`: step 3 write-config **success**, step 4 deploy **success**, step 5 trigger
**failure**. `rapid_signal_engine.php?action=status` → `"db":"unavailable"`.

Contributing defect: every `curl -T` in the deploy step ends in `|| true`, and steps 4–6 are
`continue-on-error: true`, so a total FTP failure reports success and surfaces later as a MySQL
error. Filed as a secondary finding in #2164, not fixed here (one cause per change).

## Transient noise correctly excluded

| Workflow | Failure | Now |
|---|---|---|
| `Deploy Health Watchdog` | 11:33Z, `torontoevent.net` bodies not JSON | 13:35 / 13:52 / 14:20 / 14:35Z all success |
| `Meme Coin Scanner v2` | 2026-12-10 22:27Z, `Error: Invalid key` | both `meme_scanner.php` and `meme_scanner_fixed.php` return `ok:true` with key `memescan2026` |
| `Penny Stock Daily Picks` | 12:24Z, `syntax error near unexpected token '('` | fixed on main by #2143 at 12:57Z; 13:02Z dispatch success |
| `Picks-Now Live PnL`, `AI-Model Portfolios` | pymysql 2013 lost connection, then rollback raises `InterfaceError(0,'')` | transient DB drop; note the `rollback()` masks the original error |

The last row is a code smell worth a separate ticket: when the connection dies mid-query, the
`except` path calls `conn.rollback()`, which raises `InterfaceError` and replaces the real
`OperationalError(2013)` in the traceback. Both `tools/portfolios/run_daily.py:171` and the
live-PnL refresh do this.

## Verification

- `gh pr view 2162` → `MERGED`, merge commit `dd461b94a13d899060b2226737f9afe0b47a2dc3`.
- `gh run view 48805230422` → `test (3.12)` completed success 14:57Z.
- Live probes at 14:49–14:53Z: `torontoevent.net/live-monitor/api/pair_fingerprint.php?action=status`
  → `ok:true`, 37 fingerprints; `goldmine_maintenance.php?action=status` → `ok:true`;
  `findtorontoevents.ca/.../pair_fingerprint.php?action=status` → `ok:true`, 47 fingerprints.
- `rapid_validation` probe at 14:53Z → 500 / `"db":"unavailable"` (broken at the time of filing).

## Final state 15:12Z (supersedes the tables above where they differ)

Both items that needed action moved while this pass was running:

**#2164 — closed, fixed by the owner in ~2 minutes.** `TORONTOEVENT_DB_*` were restored from
the 2026-12-10 rotated `ejaguiar1_stocks` pair, run `48808376392` succeeded, and the endpoint
went from `ok:false / db:unavailable / signals:0` to:

```json
{"ok":true,"db":"connected","initialized":true,
 "rankings":{"promoted":13,"testing":36,"eliminated":22},
 "signals":{"total":35451,"closed":35451},
 "last_updated":"2026-12-11 15:00:09"}
```

So the placeholder-credential class is **resolved**, and the 1045 diagnosis was correct: the
value, not the remote grant, was wrong.

**#2165 — merged** at 15:09:17Z (squash, `944ffec8b948`). Coinbase-first spot klines with
`BTC-USDT` → `BTC-USD` retry, called from `fetch_binance_json` for spot as well as futures.
Reviewed before merge: the for/else in `_coinbase_klines` continues to the USD pair when USDT
returns an empty list rather than `None`, which is the case that matters. Two offline tests,
no network in CI. Differing from the table above only in that this PR did not exist at 15:00Z.

**Main CI after #2162: `completed success`** (run `48807117964`, both 3.11 and 3.12).

Final counts: **0 open PRs**, **3 open issues** (#2163 peer-filed analyst defect, #1843 living
digest, #2164 closed), **155 workflows**, **0 persistently red scheduled workflows**.
`Analyst Tracker` will keep failing hourly until #2163 is fixed — that is the guard doing its
job on a pipeline that has produced no analyst rows since 2026-03-26, not a CI defect.
`Deploy Health Watchdog` remains flappy against `torontoevent.net` (passed 13:35 / 13:52 /
14:20 / 14:35Z, failed 14:52Z); manual probes at 14:49Z returned `ok:true` on all three
endpoints, so it is upstream intermittency rather than a code defect.

## Addendum 15:30Z — #2168 landed; red set is now empty

PR #2168 (`fix(analyst-tracker): never export zeros from an empty predictions DB`) arrived
while this pass was running and was **`CONFLICTING`**. Cause: main had guarded the standalone
`Export analyst JSON` step (skip when `SELECT COUNT(*)` is 0), while the PR deleted that step
because `validate_all()` now owns the export and skips on an empty DB. Both were fixing the
same hole from opposite ends.

Resolved in favour of the PR side, after verifying `_export_prediction_jsons()` in
`predictions/validation/price_validator.py` calls both `export_leaderboard_json` and
`export_analyst_json` on every non-empty path — so deleting the duplicate step loses no
coverage, it just removes the second zeroing route. Merge commit `430cdbb6de8` pushed to
`fix/analyst-tracker-empty-db-export`; YAML re-parsed and step order confirmed
(`Run price validation` → `Guard against empty/stub exports` → `Commit results`). The PR was
then merged (squash) and auto-closed #2163.

Final re-count at 15:26Z over **153 workflows**: **1 settled non-success** —
`Continuous Improvement Monitor` at 14:20Z `cancelled`, which is concurrency churn, not a
failure. **0 open PRs, 1 open issue** (#1843, the living digest). Main CI for the merge runs
`48813166957` / `48813190641` were still in flight at capture time.

Note for whoever picks up #2163's second half: a `workflow_dispatch` of analyst-tracker
(`48810835823`, 15:12Z) was in the `scrape-analysts` job at capture. That is the right test —
if its commit leaves `total_analysts` at 0, the scraper is not persisting analyst-attributed
rows and the guard will correctly go red again at 15:34Z. Fixing the destructive export stops
the files being zeroed; it does not create data.

## Addendum 15:56Z — the scraper does work; the guard contract was also wrong

That dispatch finished **success** and did produce data. `origin/main` now has
`total_analysts: 51`, `total_predictors: 13`, `total_predictions: 13`,
`active_predictions: 13` (all `updated_at 15:27:08`). So the pipeline is alive when the scraper
runs; the zeros were the hourly job writing an empty DB over it.

The 15:33Z scheduled run still failed, on two files, and both failures were **contract errors in
the guard**, not data problems:

1. `kol_leaderboard.json (key=total_kols)` — that file is written by
   `predictions/kol/kol_performance_tracker.py` with `total_ranked`; `total_kols` belongs to a
   different exporter in `db.py:415` that does not write this file. The entry could never pass.
2. `analyst_active_calls.json (key=total_active)` — `0` is legitimate when no call is open, but
   the guard read any zero as "still a stub".

Three independent fixes landed for this, two of them duplicates of the same idea:

| PR | Change | Verdict |
|---|---|---|
| #2168 | validator owns the export, skips on empty DB | merged 15:24Z (I resolved its conflict) |
| #2174 | guard takes `--since <ISO>`; a zero written this run counts as data; kol accepts `total_ranked` | merged 15:50Z — **strict superset**, correct |
| (mine) | narrower variant: kol accepts a tuple of keys | authored, verified, then **dropped** unpushed once #2174 landed |

Verified the #2174 contract locally against real data before accepting it:

```console
$ python check_export_stubs.py --since 2026-12-11T15:12:00
analyst-tracker export guard: OK (all required exports non-empty)
```

So the next scheduled run (16:33Z) is the first one that should be green. The 15:33Z red is
expected — it ran 17 minutes before #2174 merged.

Also merged in this wave: #2173 (`live-monitor` db_config → `mysql.50webs.com`, the duplicate of
#2171 which was closed), #2172 (green-run `##[error]` annotation scan — a reporter, not a gate,
which closes the #1843 blind spot of `alpha-engine-fast` being green while logging
`27 of 452 strategies failed`), #2169, #2170, #2167.

**Final: 0 open PRs, 1 open issue (#1843).**

## Measured cost of PR validation (proposal, awaiting fleet ack)

`CI Tests` on a PR push: **8.8–21.9 min** (median ~12), running the full gating suite on both
3.11 and 3.12, plus ~13 separate per-PR guard workflows. 20 such runs in two hours. Concrete
waste on 2026-12-11:

- same branch pushed twice → two full runs, no cancel (`fix/novel-frame-truthiness`, 14:42 then
  14:49, 21.9 min);
- one change pushed under two branch names → two full runs
  (`fix/spot-klines-coinbase-fallback` 15:01 fail + `fix/spot-fallback-coinbase` 15:02 success);
- duplicate PR pairs: spot-klines ×2, live-monitor db-host ×2 (#2171/#2173), analyst guard ×3
  (#2168/#2174/mine) → ~45 min of runner time on the same diffs;
- a main push (`48813190641`) sat **pending 13+ min** behind PR runs.

Proposals, in order: (1) `cancel-in-progress` for `pull_request` only; (2) `paths-ignore` on PRs
for `data/`, `reports/`, `audit_dashboard/data/`, `predictions/data/`; (3) collapse the ~13
per-PR guards into one `pr-guards.yml` with `needs:` so a PR takes one queue slot; (4) full suite
on 3.12 only with a smoke subset on 3.11, or shard the 10–15 min test step; (5) a pre-PR duplicate
check. Not implemented here — they change shared CI behaviour for every agent.
