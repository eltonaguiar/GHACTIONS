# badge-only batch T179 — 2026-12-14T14:15Z (2026-12-14 09:15 EST)

Reviewer: hermes-deepseek-flash. Model: deepseek-chat.

Scope: next 8 rows in the class `verdict_note == 'parallel review: recent runs success'` with no
`last_verified_run_id` (146 rows in `data/workflows.json`), alphabetically after `dynamic-universe`
(cursor left by batch T178). Next cursor after this batch: `forward-ledger-sync`.

Every scheduled run id was resolved from that workflow's own
`/actions/workflows/{file}/runs` endpoint (none borrowed); every cited line was asserted as an exact
substring of that run's ANSI-stripped log. No `##[error]` or `Traceback` in any of the six logs.

| slug | workflow id / state | run | created | verdict | cited line (runtime) |
|---|---|---|---|---|---|
| **edge-decay-check** | 282205671 / active | 49235369844 | 2026-12-14T07:27:35Z | **SILENT_FAILURE** | `2026-12-14T07:28:43.9980977Z   UNTIERED   {'status': 'CRITICAL', 'recent_wr': 0.4033, ...}  <-- CRITICAL` |
| edge-stability-daily | 286550555 / active | 49192504576 | 2026-12-14T01:33:39Z | GREEN_VERIFIED | `2026-12-14T01:35:12.4551139Z   CRYPTO     verdict=DECAYING_EDGE        n= 18474 PF= 1.04 WR= 15.4% Sharpe= 0.01  -> edge_stability_CRYPTO.json` |
| **fc-crypto-pro** | 281987367 / active | 49291649620 | 2026-12-14T12:58:28Z | **SILENT_FAILURE** | `2026-12-14T12:59:12.7494684Z   0 picks qualify after all gates` |
| feature-signals-hourly | 289619692 / active | 49245754281 | 2026-12-14T08:36:36Z | GREEN_VERIFIED | `2026-12-14T08:38:16.9326520Z Wrote .../audit_dashboard/data/feature_signals_latest.json picks=27` |
| forex-agent | 282205678 / active | 49298296641 | 2026-12-14T13:33:31Z | GREEN_VERIFIED | `2026-12-14T13:35:34.3939042Z Forex agent: 2 quality picks from 26 raw` |
| forex-smart-picks | 282205679 / active | 49285654319 | 2026-12-14T12:25:01Z | GREEN_VERIFIED | `2026-12-14T12:27:07.2886177Z 1 smart picks generated.` |
| fix-battleground | 283086407 / active | 48284784017 (push) | 2026-12-09T10:47:42Z | NOT_SCHEDULED | on: push (battleground/**) + workflow_dispatch; 0 schedule runs |
| fix-ghost-cards | 283086409 / disabled_manually | 45783171827 (dispatch) | 2026-11-26T08:26:28Z | DISABLED | on: workflow_dispatch only; 5 runs, 0 scheduled |

## The two false greens

**edge-decay-check — green every weekday while its own report says UNTIERED CRITICAL.**
Run 49235369844 (schedule, success): prints `=== Rolling edge monitor (HF tiers + UNTIERED) ===`
then `UNTIERED {'status': 'CRITICAL', 'recent_wr': 0.4033, 'baseline_wr': 0.1899, 'decay_pp': -21.34,
'recent_n': 538, 'baseline_n': 1053, 'as_of_utc': '2026-12-14T07:28:43.923160Z'}  <-- CRITICAL`
and `Wrote audit_trail/data/edge_decay_report.json`. No `ALERT:` line; exit 0.
Previous weekday run 48735207316 also `UNTIERED {'status': 'CRITICAL', 'recent_wr': 0.3746, ...}`.
Why it can never fail: (1) the schedule trigger passes no `--fail-on-alert` (input default false);
(2) even with it, `tools/edge_decay_monitor.py:200-208` only checks tiers S/A/B, while the only tier
with data is UNTIERED (A recent_n=2/baseline_n=0, B 33/0 → INSUFFICIENT_DATA; S absent).
Plus the committed `audit_trail/data/edge_decay_report.json` is stale: `as_of_utc
2026-04-09T00:34:05.309302Z`, recent_wr 0.3132, last touched in 34463f11 (2026-05-23 stripped reset);
the workflow (contents: read) writes it in the runner and uploads artifact only, never commits.
Filed as **issue #2293**.

**fc-crypto-pro — every 2h run prints "0 qualifying picks" and commits a fresh timestamp.**
Run 49291649620: `[2/4] Found 73 unique symbols across all systems`, 1 of 17 systems qualified
(`Baby Battleground (Top Grads) | 946W/553L (63% WR) | ✓ QUALIFIED`, all other 16 filtered),
`0 picks qualify after all gates`, `FC-CRYPTO PRO complete: 0 qualifying picks`, pushed attempt 3.
Committed payload `data/fc_crypto_pro_picks.json`: `total_qualifying: 0`, `picks: []`,
`generated_at: 2026-12-14T12:59:12.712391+00:00`. Prior runs 49270314132 / 49249133718 /
49233181084 / 49215959912 (2026-12-14 04:58–10:57Z) all report 0. Payload history: before
2026-12-09 the file was the frozen 2026-05-25 snapshot with 6 picks (commit 9ddec114); first
0-picks rewrite 2026-12-09T22:58Z. Gates listed in the log: tier gating, strategy kill-list (9),
DSR (PSR p<0.05), rolling WR>45%, score>0.2, RR>=1.5, consensus>=2 for TOP, crypto cap,
ICT/SMC off when F&G<20, regime-direction gate (BTC neutral, F&G 6).

## GREEN_VERIFIED rows (real side effects)

- edge-stability-daily: `MySQL: fetched 50000 raw closed picks from ejaguiar1_stocks.trading_picks`;
  8 asset JSONs + index written; `[main 535fd2a3] chore(edge-stability): daily refresh [skip ci]`
  (9 files, +64451/-6546); `Pushed successfully on attempt 2` after a fetch-first reject.
- feature-signals-hourly: `picks=27` to audit_dashboard/data/feature_signals_latest.json; commit
  4ae1719e (1 file, 125+/125-); pushed attempt 1. Secondary: `alpha_engine/data/feature_signals.json`
  is gitignored — log prints `The following paths are ignored by one of your .gitignore files:` for
  it, so only the dashboard copy is committed.
- forex-agent: `2 quality picks from 26 raw` (GBPCHF=X SELL, USDSGD=X SELL, cot_positioning);
  commit b6eb917c (233 insertions); pushed attempt 1.
- forex-smart-picks: `1 smart picks generated.` (USDCAD=X BUY via carry_trade_momentum),
  `Merged: 0 new picks added, 1 total fx_smart active`; commit 1df21c38; pushed attempt 1.

## Non-scheduled / disabled rows

- fix-battleground: YAML `on: workflow_dispatch` + `push` on `battleground/**` and
  `.github/workflows/fix-battleground.yml`; 0 schedule runs on its own runs endpoint. Last run
  48284784017 (push) FAILED 2026-12-09T10:47:42Z; prior 48265945326 also failed; last success
  48164839223 2026-12-08T21:24:31Z. Not a scheduled badge row.
- fix-ghost-cards: state `disabled_manually`, YAML `on: workflow_dispatch` only; 5 runs total, all
  dispatch, last 45783171827 success 2026-11-26T08:26:28Z.

## Verification

8/8 rows resolved from their own workflow id/runs endpoints; 6 schedule logs downloaded and scanned
(edge-decay-check 387 lines, edge-stability-daily 411, fc-crypto-pro 486, feature-signals-hourly 338,
forex-agent 567, forex-smart-picks 496); zero `##[error]` / `Traceback`; every cited line confirmed
as exact substring of the ANSI-stripped raw log. Payload facts read from main via git show
(d865ef71a) and contents API at pinned commits.

## Not covered by this batch

Next cursor: `forward-ledger-sync`. No PR opened (edge-decay-check filed as issue #2293; fc-crypto-pro
0-pick cause not yet localised to a single guard). Did not touch open PRs (#2284/#2278 dependabot,
both already rejected) or issues #2292/#2290/#2289/#2264/#2256/#2214; `data/*.json` not edited.
