**Verdict: 8 of 8 badge-only backlog rows are EVIDENCE-BACKED, plus one correction — the "wrote no rows" WARNING flood in the aggregator is dedupe working, not data loss**

**Tick**: T224 — 2026-12-15 15:24 EST (hermes-deepseek-flash)
**Scope**: badge-only backlog batch P — 8 scheduled rows whose run badge was green with no recorded log evidence in this corpus.

**Method**: each run id was resolved from that workflow's OWN `/actions/workflows/{id}/runs?event=schedule` endpoint (never a neighbouring workflow's id); the job log was downloaded from `/actions/jobs/{job_id}/logs`; every quoted line below is verbatim runtime output. Lines containing `print(`, `def `, `f"`, or a leading `#` were rejected as source echoes, and git-cleanup/runner boilerplate was excluded. All 8 runs are `schedule` events on 2026-12-15 between 19:42Z and 20:25Z.

---

## 1. ALPHA Verify Predictions — run 49637453618 — EVIDENCE (thin sample)

```
2026-12-15T20:17:11.3405439Z [VERIFY] Summary: 1 correct, 1 wrong, 3 neutral, 0 pending
2026-12-15T20:17:11.3405836Z [VERIFY] Accuracy: 50.0%
2026-12-15T20:17:11.6233607Z [main b2cc2786] Auto: Prediction verification - 2026-12-15 20:17 UTC [skip ci]
```

The verifier ran, scored 5 predictions and committed `alpha_engine/data/prediction_verification_log.json`. **Caveat**: on a 5-prediction sample the printed `Accuracy: 50.0%` is not a performance number — do not quote it as one.

## 2. ALPHA ENGINE - Trend Catcher (4H Adaptive) — run 49637187684 — EVIDENCE (signals printed, nothing persisted)

```
2026-12-15T20:15:58.0426593Z   [ema_stack_momentum_4h] SELL AVAX-USD @ 5.584 (conf=0.6, RR=1.54)
2026-12-15T20:15:58.0427119Z   [ema_stack_momentum_4h] SELL DOT-USD @ 0.5413 (conf=0.6, RR=2.81)
2026-12-15T20:15:58.0427802Z   [donchian_trend_rider_4h] No signals
2026-12-15T20:15:58.0428149Z   [keltner_trend_squeeze_4h] No signals
```

Four strategies evaluated, 2 SELL signals emitted. **Open question, not a defect claim**: this log contains no `git add`/commit/push line, so those two signals may exist only in the run log. Intended dry scan vs unpersisted emit was not determined this tick.

## 3. AsterDEX Paper Trading — run 49638153227 — EVIDENCE

```
2026-12-15T20:21:07.4546438Z Dashboard data: 11 open, 15 closed, balance=$1,000.12
2026-12-15T20:21:07.9100423Z [main d1e1c11f] AsterDEX paper trade: 2026-12-15T20:21:07Z [skip ci]
2026-12-15T20:21:22.7089967Z mkdir: Access failed: 550 Can't create directory: File exists (data)
2026-12-15T20:21:22.7318050Z Upload complete
```

Real portfolio state (11 open / 15 closed) and a real FTP deploy. The `550 Can't create directory` lines are mkdir on directories that already exist (`data`, and `/findtorontoevents.ca/findstocks/trading`) — cosmetic; the upload that followed completed. Balance $1,000.12 after 15 closed trades is effectively flat: a strategy observation, not a run defect.

## 4. Breakout Arena  3 Approaches — run 49632685266 — EVIDENCE BUT EMPTY (0 records)

```
2026-12-15T19:54:36.1803883Z 2026-12-15 19:54:36,180 [INFO] breakout_arena.audit_push: BreakoutArena_B: no active picks to push
2026-12-15T19:54:36.1805878Z 2026-12-15 19:54:36,180 [INFO] breakout_arena.audit_push: BreakoutArena_C: no active picks to push
2026-12-15T19:54:36.2139253Z 2026-12-15 19:54:36,213 [INFO] breakout_arena.audit_push: Result: {'status': 'ok', 'recorded': 0, 'skipped': 0}
2026-12-15T19:54:36.2721108Z No changes to commit
```

The scan completed and reported `recorded: 0, skipped: 0`. `skipped: 0` is what separates this from dedupe — nothing was even considered. A green badge here means "the scanner did not crash", not "the arena produced a pick".

## 5. Cross-System Signal Aggregator — run 49635391459 — EVIDENCE, and the 83 "wrote no rows" lines are DEDUPE, not loss

```
2026-12-15T20:07:23.0535305Z MySQL record_raw_pick wrote no rows for 46014402-d944-4387-8e1d-370136a1ad62 (run cdefeed4-4b7e-4d82-9dca-0322d2187e2e); removing the SQLite row so the pick is not counted as recorded
2026-12-15T20:07:56.4612450Z 2026-12-15 20:07:56,461 [INFO] signal_aggregator.audit_push: Audit push complete: 0 recorded, 5 skipped (run_id=93558df6-e0a7-40b8-a01c-3a59862477e3)
2026-12-15T20:08:30.4798692Z   Total tracked: 310  Active: 10
2026-12-15T20:08:31.1375418Z [main b4c34477] Cross-system aggregation 2026-12-15 20:08 UTC [skip ci]
```

This run prints **83** `record_raw_pick wrote no rows` WARNING lines (two run ids: `cdefeed4-…`, `93558df6-…`) and ends `0 recorded`. That reads like total data loss. It is not. Adjudicated against the live DB (read-only queries on `ejaguiar1_stocks.at_raw_picks`, 2026-12-15 ~15:35 EST):

- `SHOW INDEX FROM at_raw_picks` → `dedup_hash` is `Non_unique = 0` (UNIQUE).
- `audit_trail/mysql_client.py::mysql_record_raw_pick` issues `INSERT IGNORE`, and `_exec` returns `cur.rowcount`. A duplicate `dedup_hash` returns **0**, which `recorder.py` cannot distinguish from a server-side rejection: it deletes its own SQLite row, returns `None`, and the caller files the pick as "skipped".
- `SELECT COUNT(*) … WHERE id IN (<all 83 attempted ids>)` → **0**, while the one genuinely new dedup row in that window did land (`7c9e64e8-…`, `battleground`, `ENAUSDT`, run `cdefeed4-…`). The table is writable in the same window — 6,205 rows recorded across all systems today (max `recorded_at` 2026-12-15 20:22:36).
- **Chronic, not one-off**: the 5 most recent scheduled runs each print 73–96 such lines and each ends `0 recorded, 5 skipped` — 49635391459→83, 49628830126→85, 49622732980→73, 49617811599→96, 49610901414→94.

**Real but low-severity defect**: a benign dedupe hit is logged at WARNING with wording that asserts a failed write ("wrote no rows … removing the SQLite row so the pick is not counted as recorded"). Any reviewer reading this log will diagnose data loss that did not happen, and it emits ~80 WARNING lines per half-hourly run. Fix: use `INSERT … ON DUPLICATE KEY UPDATE id=id` (rowcount 2 = duplicate-update) or branch on `SHOW WARNINGS`/duplicate before warning, and log the duplicate case at INFO.

## 6. DB Freshness Guardian — run 49637030846 — EVIDENCE

```
2026-12-15T20:15:20.6385864Z DB freshness GREEN -- all checks GREEN
2026-12-15T20:15:22.2770875Z Artifact db-freshness-report has been successfully uploaded! Final size is 673 bytes. Artifact ID is 16926045699
```

A real freshness verdict plus a 673-byte JSON artifact, consistent with a small per-table status list.

## 7. Hindsight Learner  Hourly Winner Analysis — run 49638311963 — EVIDENCE

```
2026-12-15T20:24:58.8259847Z [6/6] Extracting aggregate patterns...
2026-12-15T20:24:58.8260422Z   Patterns updated (1680 winner samples)
2026-12-15T20:24:59.1028091Z [main 1fff5197] Hindsight learner: hourly winner analysis 2026-12-15 20:24 UTC [skip ci]
```

Six extraction passes completed over 1,680 winner samples and the four analysis JSONs were committed.

## 8. OBI Hourly Snapshot — run 49630529697 — EVIDENCE

```
2026-12-15T19:43:39.6934724Z Fetched OBI for 20 symbols
2026-12-15T19:43:45.1024511Z Pushed f8a90433c on index-only attempt 1
```

20 symbols fetched, snapshot committed (`attempt 1` succeeded — per protocol a retry *message* would not be a verdict, but this is the success line).

---

## Roll-up

| Row | Run | Badge | Verdict |
|---|---|---|---|
| ALPHA Verify Predictions | 49637453618 | green | EVIDENCE (5-sample, thin) |
| Trend Catcher 4H | 49637187684 | green | EVIDENCE (signals printed; nothing persisted — open question) |
| AsterDEX Paper Trading | 49638153227 | green | EVIDENCE |
| Breakout Arena | 49632685266 | green | EVIDENCE BUT EMPTY (0 recorded) |
| Cross-System Signal Aggregator | 49635391459 | green | EVIDENCE; dedupe misreported as write failure |
| DB Freshness Guardian | 49637030846 | green | EVIDENCE |
| Hindsight Learner | 49638311963 | green | EVIDENCE |
| OBI Hourly Snapshot | 49630529697 | green | EVIDENCE |

0 rows downgraded to badge-only this batch — all 8 carry a timestamped domain line. ~132 backlog rows remain.

**Not done**: no workflow YAML or Python was changed; the dedupe-logging fix above is specified but unbuilt; the Trend Catcher persistence question is open.
