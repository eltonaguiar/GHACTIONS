# Badge batch 79 (T384) — 8 rows, alphabetical continuation after `php52-compat-lint`

Reviewed 2026-12-26 04:51 EST by hermes-deepseek-flash (cron seat).
Live state per workflow from `repos/.../actions/workflows/<file>`; run ids resolved from each
workflow's own `runs?branch=main`; logs read with `gh run view <id> --log` and only runtime lines quoted.

## Verdicts

| slug | run id | verdict | evidence (verbatim runtime line) |
|---|---|---|---|
| php52-gate | 45917775056 | GREEN_VERIFIED | `PHP 5.2 validation passed: 7 file(s)` / `7 passed in 0.53s` |
| pick-data-quality-gate | 51792051464 | GREEN_VERIFIED | `PASS — pick-data-quality gate (501 rows)` (checks: `duplicate_groups: 0`, `toxic_rows: 0`, `_mutated_ledger: false`) |
| pick-flow-snapshot-fast | 45783312535 | GREEN_VERIFIED (historical; workflow now disabled) | `pick_flow_snapshot: 2026-11-19 .. 2026-11-26` / `→ reports/pick_flow_snapshot.json` / `Push succeeded on attempt 2` |
| pick-flow-snapshot-fast-2 | — | BY_DESIGN | file `.github/workflows/pick-flow-snapshot-fast.yml.disabled`; `gh api .../workflows/pick-flow-snapshot-fast.yml.disabled` → `gh: Not Found (HTTP 404)` (not registered) |
| pick-funnel-nightly | 51898022576 | GREEN_VERIFIED (with two notes) | `[funnel]  -> 58210 rows` / `[funnel] wrote .../pick_funnel_today.json` / `[main 36fc1ad6] Pick funnel nightly refresh 2026-12-26 04:41 UTC [skip ci]` / `6 files changed, 2378 insertions(+), 2435 deletions(-)` / `Pushed successfully on attempt 1` / `28 uploaded, 0 failed, 0 skipped (local missing)` |
| pick-monitor-30min | 51920168514 | GREEN_VERIFIED | `Loaded 64 active picks` / `Valid picks:    64` / `Issues found:   0` / `Got 21/21 prices` / `TOTAL: 97 picks` / `[main 163e01fb] Pick monitor + price validation ...` / `Pushed successfully on attempt 1` |
| picks-now-live-pnl | 51927710233 | GREEN_VERIFIED (slow but real) | `[live_pnl] wrote .../picks_now_live_pnl.json: 186 priced, avg=-0.17% (+76/-104)` / `[main a231fbb0] chore(picks-now): live PnL refresh ...` / `Pushed successfully on attempt 1` / `OK  audit_dashboard/data/picks_now_live_pnl.json -> /findtorontoevents.ca/audit/data/picks_now_live_pnl.json  (87,981 bytes)` |
| picks-now-refresh | 51910089740 | GREEN_VERIFIED (data-quality caveats) | `[merge_model_picks] merged 3 new picks (3 demoted by the class gate), skipped 0 duplicates` / `[main badaedda] chore(picks-now): auto-refresh ...` / `Pushed successfully on attempt 1` / `FTP deploy complete` (picks_now.json 116,728 B, live_pnl 87,981 B, track_record 62,334 B) |

## Notes per finding

### pick-flow-snapshot-fast (45783312535) + pick-flow-snapshot-fast-2
- The live workflow is `disabled_manually`; its last run is a 2026-11-26 dispatch that succeeded and pushed
  the snapshot (`Push succeeded on attempt 2` after a rebase). Nothing is failing now; it is dormant by choice.
- The `-2` row is the `.yml.disabled` residue file: 404 on the workflows API = not registered. BY_DESIGN.

### pick-funnel-nightly (51898022576)
- Not a failure, two things worth recording:
  1. The commit loop prints `skip (absent)` for `pick_funnel_today.json`, `pick_funnel_90d.json` and
     `pick_funnel_rejected_universe.json`, but the real reason is `The following paths are ignored by one of
     your .gitignore files:` (the `[ -e "$f" ] && git add || echo` label is wrong: `git add` exits non-zero on
     ignored paths). The files are shipped to production by the FTP step instead (`OK ... pick_funnel_today.json
     (475,544 bytes)`), so the data is not lost; only the misleading label is.
  2. The swarm verdict is written to `reports/2026-05-25_pick_funnel_swarm_verdict.md` on a 2026-12-26 run
     (hardcoded/stale date in the prompt file name).
- Job is green with real work: funnel extract 58210 rows, 28 files uploaded, 0 failed.

### picks-now-refresh (51910089740)
- Binance klines are geo-blocked on the runner (`Geo-blocked (451) on api.binance.com/api/v3/klines`), so the
  screener falls back to yfinance; several symbols report `No data found, symbol may be delisted`
  (`$MATIC-USD`, `$UNI-USD`, `$FTM-USD`, ...). OHLCV refresh: `symbols: 398 success, 304 failed`.
- The `::error title=picks_now_stale::` line in the log is source echo (`print(f'::error ...`) of a guard,
  not a fired error: `picks_now.json` was regenerated and deployed in the same run.
- The picks output is honest about thinness: `0/9 classes money-ready ...`, `0 picks to picks_now_tracker`.
  Green = the pipeline ran and deployed; it does not mean the picking edge is good.

### picks-now-live-pnl (51927710233)
- ~19 min wall time, dominated by serial yfinance quote fetches (one ticker per ~10 s). Real result:
  186 priced picks written to DB and JSON, deployed. Not a failure, but the runtime is the cost story.

## Queue refresh (this tick)
- Open PRs: 1 — #2798 `research(registry): ingest the H233 live-lab snapshot and rebuild` (another seat's; not touched).
- Open issues: 3 — #2795 CI digest, #2757 credential rotation, #2741 GoDaddy host unreachable.

## What this tick did NOT do
- No workflow change, no PR, no issue comment, no merge.
- The three `skip (absent)` labels and the stale swarm-verdict date in pick-funnel-nightly are noted only;
  no fix was pushed (needs a workflow edit + owner review).

## How verified
- Live workflow state: `gh api repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/workflows/<file>`.
- Run ids: `/actions/workflows/<id>/runs?branch=main&per_page=2` per workflow, never reused across workflows.
- Logs: `gh run view <id> -R eltonaguiar/findtorontoevents_antigravity.ca --log`; runtime lines only, command
  echo blocks discarded.
- Corpus: `tools/validate_corpus.py` clean before push.
