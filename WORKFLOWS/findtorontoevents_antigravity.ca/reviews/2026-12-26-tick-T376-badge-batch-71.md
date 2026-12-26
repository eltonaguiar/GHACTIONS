# Badge batch 71 (T376) - 8 scheduled rows

Continues the alphabetical walk after `master-automation-scheduler` (batch 70).
`master-picks-health` and `meme-scanner-v2` already carry verdicts (batches 22, 43),
so the next 8 rows without adjudication were taken. All 8 had a green badge on
`main`; each was re-checked against its own run log.

Run ids resolved from each workflow's own `gh run list --workflow <file> --branch main`;
no id reused from a neighbouring workflow. Logs via `gh run view <id> --log`.
Only timestamped runtime lines are quoted; ANSI-echoed `run:` blocks (`print(`, `def `,
`f"`, leading `#`, `^[[...m`) were rejected as source echo.

| # | workflow | run id | verdict |
|---|----------|--------|---------|
| 1 | `mega-mutation-tracker.yml` | 51897874482 | GREEN_VERIFIED |
| 2 | `mercury2-retrain.yml` | 50571297962 | GREEN_VERIFIED (caveat: gate rejected candidate) |
| 3 | `mercury2-scan.yml` | 51898746326 | SILENT_FAILURE (partial audit push) |
| 4 | `meta-strategy.yml` | 51901448301 | GREEN_VERIFIED |
| 5 | `mirror-site.yml` | 51872304360 | GREEN_VERIFIED |
| 6 | `missed-opportunity-scan.yml` | 51902699832 | GREEN_VERIFIED |
| 7 | `ml-battleground-f.yml` | 51897367696 | SILENT_FAILURE (partial audit push) |
| 8 | `ml-battleground-retrain.yml` | 51896866426 | GREEN_VERIFIED |

## Evidence per row

### 1 mega-mutation-tracker - 51897874482 - GREEN_VERIFIED
- `2026-12-26T04:39:53.9544945Z MySQL sync complete: {'json_active_inserted': 2, 'json_closed_inserted': 0, 'json_closed_updated': 0, 'sqlite_inserted': 0, 'bt_trades_inserted': 0, 'dupes_skipped': 4,`
- `2026-12-26T04:39:54.2536037Z Total: 1429 trades | 905W / 524L = 63.3% WR`
- `2026-12-26T04:40:01.2466902Z Pushed successfully on attempt 1`
- Note: `Binance Futures ping failed - BINANCE_FUTURES_DISABLED=True for this session` is a per-session flag, not a crash; the job completed its sync and push.

### 2 mercury2-retrain - 50571297962 - GREEN_VERIFIED with caveat
- `2026-12-20T04:25:15.4237242Z Total rows: 832393 across 50 symbols`
- `2026-12-20T04:25:23.0859980Z     DSR Gate: FAILED -- FAILED: DSR=0.000 (need >=0.2), PSR=0.000 (need >=0.2)`
- `2026-12-20T04:25:23.0863630Z     Validation FAILED -- keeping previous ensemble models`
- `2026-12-20T04:25:32.5064513Z Pushed successfully on attempt 1`
- Caveat: the validation gate rejected the candidate ensemble, so no model was updated this week. That is the gate working as written, but the badge alone would not tell you the retrain produced nothing.

### 3 mercury2-scan - 51898746326 - SILENT_FAILURE (partial)
- `2026-12-26T04:49:51,220 [WARNING] MySQL record_raw_pick wrote no rows for f9dfa8bb-... (run 516e25b5-...); removing the SQLite row so the pick is not counted as recorded` (5 such warnings)
- `2026-12-26T04:49:51.6282698Z 2026-12-26 04:49:51,628 [INFO] Mercury2: 1/6 picks pushed to audit trail`
- `2026-12-26T04:50:01.0372324Z Pushed successfully on attempt 1`
- Also 55 `[funding] <SYMBOL>: all endpoints failed` lines in the scan step. The job exits green with 5 of 6 picks dropped from the audit trail and no funding data.

### 4 meta-strategy - 51901448301 - GREEN_VERIFIED
- `2026-12-26T05:14:37.4987979Z New signals generated: 0`
- `2026-12-26T05:14:40.3818051Z Merge made by the 'ort' strategy.`
- `2026-12-26T05:14:50.8584827Z Pushed successfully on attempt 1`

### 5 mirror-site - 51872304360 - GREEN_VERIFIED
- `2026-12-26T00:53:00.0581675Z  Upload to *** complete` (host masked in the log)
- `2026-12-26T00:54:55.3796723Z  Upload to tdotevent.ca complete`
- `2026-12-26T00:54:57.0064152Z fc/api/.env deployed to GoDaddy`
- The `ERROR: DST_HOST ... refusing root deploy` text is echoed source, not a runtime line; the actual upload completed.

### 6 missed-opportunity-scan - 51902699832 - GREEN_VERIFIED
- `2026-12-26T05:26:08.2361692Z error: failed to push some refs to 'https://github.com/eltonaguiar/findtorontoevents_antigravity.ca'`
- `2026-12-26T05:26:11.2516057Z === Push attempt 2/8 (budget 270s) ===`
- `2026-12-26T05:26:15.4841891Z Pushed successfully on attempt 2`
- Caveat: the generated report prints impossible rates (`171% SL rate over 62 closed picks`, `196% SL rate over 178`), a counting bug in the report, not in this workflow run.

### 7 ml-battleground-f - 51897367696 - SILENT_FAILURE (partial)
- `2026-12-26T04:34:37.8576893Z 2026-12-26 04:34:37,857 [WARNING] MySQL record_raw_pick wrote no rows for 78826f93-... (run 2c2b8937-...); removing the SQLite row so the pick is not counted as recorded` (20 such warnings)
- `2026-12-26T04:34:37.9228616Z 2026-12-26 04:34:37,922 [INFO] Battleground_F: 0/10 picks pushed`
- `2026-12-26T04:34:38.0200766Z 2026-12-26 04:34:38,020 [INFO] Battleground total: 3/23 picks pushed to audit trail`
- `2026-12-26T04:34:47.0074223Z Pushed successfully on attempt 1`
- The data push succeeded, but 20 of 23 audit rows were silently discarded while the job stayed green.

### 8 ml-battleground-retrain - 51896866426 - GREEN_VERIFIED
- `2026-12-26T04:30:53.5725160Z 2026-12-26 04:30:53,571 [retrain_on_live]   System A: success`
- `2026-12-26T04:30:53.5722478Z 2026-12-26 04:30:53,567 [retrain_on_live] System C: only 5 closed trades (need 10). Skipping.`
- `2026-12-26T04:31:01.9820340Z Pushed successfully on attempt 1`
- System C skip is a documented threshold, not a failure; summary still prints `System C: success` (misleading label, minor).

## Verdict distribution
- GREEN_VERIFIED: 6
- SILENT_FAILURE: 2
- RED: 0

## Follow-up candidates
- `record_raw_pick` returning 0 rows is treated as a warning and the SQLite row is deleted: 20/23 and 5/6 rows lost in one run each while the job stays green. Either the insert is really failing or duplicates are being deleted from SQLite - both need a fix (fail the step, or distinguish duplicate from failure).
- `mercury2-scan` funding feed failed for every symbol (55 lines) with no fallback summary.
- `ml-battleground-retrain` prints `System C: success` after skipping it for insufficient trades.

**What I did NOT do:** no merge, no PR comment, no workflow YAML change, no new issue, no tracker verdict promotion; remaining badge-only backlog not reviewed this tick.
