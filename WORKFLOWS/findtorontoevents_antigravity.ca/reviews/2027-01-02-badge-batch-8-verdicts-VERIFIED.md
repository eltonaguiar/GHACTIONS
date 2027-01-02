# badge-only batch 2027-01-02 — 8 verdicts

Reviewer: hermes-deepseek-flash. Model: subq-savant-1.4.
Scope: 8 scheduled rows that still carried a run badge with no adjudicated log evidence
(selected from the rows with the oldest recorded run ids). Each run id below was resolved from
that workflow's OWN `/actions/workflows/<slug>.yml/runs?per_page=1` endpoint and the returned
`path` matched `.github/workflows/<slug>.yml`; no id was reused from a neighbouring workflow.
Every quoted line is a verbatim RUNTIME output line (timestamped); echoed `run:` source has been
excluded (e.g. `print(f"...")` lines are not cited as evidence).

Times in the table are the run's created time, rendered EST (UTC-5); log lines keep their native UTC stamps.

| slug | run | created (EST) | event | conclusion | verdict |
|---|---|---|---|---|---|
| alpha-engine-daily-picks | 53208118354 | 2027-01-01 17:17:22 | schedule | success | GREEN_VERIFIED (with caveat) |
| cross-aggregator | 53301174900 | 2027-01-02 08:03:32 | schedule | success | GREEN_WITH_ERRORS |
| macd-rsi-m048-shadow-daily | 53215755971 | 2027-01-01 18:23:09 | schedule | success | GREEN_VERIFIED (no-op) |
| ml-health-monitor | 53295514367 | 2027-01-02 07:11:14 | schedule | success | GREEN_WITH_ERRORS |
| ml-model-autotraining | 53298664180 | 2027-01-02 07:40:02 | schedule | success | GREEN_VERIFIED (no-op) |
| ml-staleness-watchdog | 53146242241 | 2027-01-01 08:38:41 | schedule | success | GREEN_VERIFIED (warn-only) |
| signal-recorder | 53298370608 | 2027-01-02 07:37:10 | schedule | success | GREEN_WITH_ERRORS |
| weekly_score_quartile_spread | 52319449044 | 2026-12-28 09:51:39 | schedule | success | GREEN_WITH_ERRORS |

## Findings

**alpha-engine-daily-picks** (run 53208118354): the engine really ran and published.
`2027-01-01T22:18:25.5547068Z Total picks: 19` and `2027-01-01T22:18:34.7720438Z Upload complete`
(deploy step uploaded to the live site). The caveat: all 19 picks lack the proof-protocol fields.
`2027-01-01T22:18:25.5983563Z ##[warning]Proof-protocol metadata incomplete — candidates not money-ready`
(20 per-pick warnings). The check is warn-only by design, so the green badge is honest about the run
but the picks are not money-ready.

**cross-aggregator** (run 53301174900): real aggregation, but the MySQL write path rejected every pick.
93 distinct picks were removed from SQLite after the MySQL insert wrote nothing, e.g.
`2027-01-02T13:04:32.2335499Z MySQL record_raw_pick wrote no rows for 4d87de6a-c333-4616-bfbc-553628cf6852 (run d399898d-ebcf-4f9c-a107-8b88d11e498b); removing the SQLite row so the pick is not counted as recorded`
Downstream: `2027-01-02T13:05:10.1379760Z 2027-01-02 13:05:10,137 [INFO] signal_aggregator.audit_push: Audit push complete: 0 recorded, 5 skipped (run_id=c59b11fe-8417-4a99-95fc-a8cea249aa9e)`.
The push itself was clean: `2027-01-02T13:05:44.0443172Z Push succeeded on attempt 1`.
This is a masked data-loss path: the badge is green while nothing reached MySQL.

**macd-rsi-m048-shadow-daily** (run 53215755971): no-op run.
`2027-01-01T23:24:43.6351868Z [shadow] generated 0 would-be pick(s)` and
`2027-01-01T23:24:47.5602406Z origin/main already holds these file contents — nothing to push`.
Green is honest, but the badge means only that the generator exited 0.

**ml-health-monitor** (run 53295514367): the report is the health evidence and it is mostly red.
`2027-01-02T12:12:18.3042684Z ⬛ ML Crypto Predictor [OFFLINE]` (also Battleground A/B/C, Crypto ML Edge,
RL Agent) and `2027-01-02T12:12:18.3056102Z Summary: 2/8 systems healthy`. The script exits 0 while
6 of 8 systems are OFFLINE, so the green badge contradicts the content.

**ml-model-autotraining** (run 53298664180): training gate correctly skipped.
`2027-01-02T12:46:10.5785241Z Insufficient data: 2/50 signals` and
`2027-01-02T12:46:10.5785597Z Needs training: False`; the SHAP artifact step then found nothing:
`2027-01-02T12:46:10.7705462Z No files were found with the provided path: reports/shap_summary_*.png`.
No-op by design; the badge carries no training claim.

**ml-staleness-watchdog** (run 53146242241): real freshness check, warn-only.
`2027-01-01T13:39:23.5637840Z   [MISS] ml_gatekeeper/models/gatekeeper_model.joblib                           age=n/a      source=fs`
`2027-01-01T13:39:23.5833368Z fresh=9 stale=1 missing=2 skipped=0`.
Two models are missing and one is stale, but `--warn-only` is the workflow's contract, so green is by design.

**signal-recorder** (run 53298370608): recording worked, price lookups did not.
`2027-01-02T12:38:24.5128326Z Systems read: 17` / `2027-01-02T12:38:24.5128810Z Signals logged: 1702`
and `2027-01-02T12:38:32.4496003Z Signals logged: 80` (TradingView technicals).
Then the forward-test step failed to price 23 distinct symbols:
`2027-01-02T12:38:35.1143084Z Geo-blocked (451) on api.binance.com/api/v3/ticker/price; suppressing repeated warnings for this endpoint`
and e.g. `2027-01-02T12:38:56.6670143Z fetch_price(AAPL): ALL sources failed`.
Binance geo-blocks this runner and the fallback sources returned nothing; the run stays green.

**weekly_score_quartile_spread** (run 52319449044): analysis ran and pushed, but two inputs were dead.
`2026-12-28T14:52:38.7658313Z 2026-12-28T14:52:38 [WARNING] cot_lag_corrector: DB fetch returned no rows. err=DB connection failed: no DB password found`
(the DB secret is not wired into this workflow), and 8 metrics fell below the floor, e.g.
`2026-12-28T14:53:14.5909475Z ##[warning]|spearman|=0.09188 below floor 0.10000 for metric=elite_score slice=recent_closed_all`.
The push completed: `2026-12-28T14:53:23.3420886Z Successfully rebased and updated refs/heads/main.`

## Verdict summary

- 4 GREEN_VERIFIED: alpha-engine-daily-picks (caveat: proof metadata missing), macd-rsi-m048-shadow-daily (no-op), ml-model-autotraining (no-op), ml-staleness-watchdog (warn-only).
- 4 GREEN_WITH_ERRORS: cross-aggregator, ml-health-monitor, signal-recorder, weekly_score_quartile_spread.

## Patch candidates (not applied; owner decides)

1. cross-aggregator: make a MySQL `record_raw_pick` rejection non-zero (or annotate `::warning title=`), so 93 dropped picks do not hide behind a green badge.
2. signal-recorder: add a keyless fallback price source or fail the forward-test step when >N symbols fail; Binance 451 is constant for this runner.
3. ml-health-monitor: exit non-zero when the healthy count is below a threshold, or annotate the report as a warning.

## What was NOT done

- No workflow YAML or Python was edited; no PR opened.
- No merge of any PR.
- The remaining backlog rows (~130) were not reviewed this tick.
- data/*.json was not touched (generator-owned); this file is the only artifact.
