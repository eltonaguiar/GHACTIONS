# Tick T385 - badge batch 81

Run time: 2026-12-27 17:20 EST (2026-12-27 22:20Z)
Scope: 8 workflow rows, alphabetical continuation after `quan-engine-live` (batch 80). Every row was `active`
in the live registry and had a recent `schedule` run on main, so each got a log review rather than a status-table read.
Verdicts: 6 GREEN_VERIFIED, 1 MASKED_GREEN, 1 NO-OP GREEN.

Method: live `state`/`path` per workflow from `GET /repos/.../actions/workflows/<file>`; run id resolved from each
workflow's own `/actions/workflows/<id>/runs?branch=main`; every log pulled with
`GET /repos/.../actions/runs/<id>/logs` (zip, unzipped in memory) and only timestamped runtime lines quoted -
echoed `run:` blocks, `[command]` lines, env blocks and git-cleanup boilerplate rejected.

| workflow | run id | state | verdict |
|---|---|---|---|
| quant-auditor-deep-nightly | 52070523737 | active | MASKED_GREEN (audit skipped, placeholder written) |
| quick-guess-ml | 52179120788 | active | GREEN_VERIFIED (0 predictions, HOLD mode) |
| rapid-validation-CLAUDECODE_Feb152026 | 52166389731 | active | GREEN_VERIFIED (warning: dashboard asset missing) |
| realtime-challenge | 52179822975 | active | GREEN_VERIFIED |
| recommended-portfolio | 52175815011 | active | GREEN_VERIFIED (warning findings) |
| refresh-creator-updates | 52045813385 | active | NO-OP GREEN (upstream HTTP 500) |
| refresh-top-movies | 52154654663 | active | GREEN_VERIFIED (push on attempt 2) |
| regime-detector | 52125066403 | active | GREEN_VERIFIED |

Not reviewed, with reason:
- `quant-auditor-fast-pr` - no run on main at all (PR-triggered workflow only).
- `queue-reaper-selftest` - newest run on main is a `workflow_dispatch` run from 2026-12-08 that was `cancelled`;
  no recent scheduled run to review.

## quant-auditor-deep-nightly - 52070523737 - MASKED_GREEN
- Latest run 2026-12-27T06:43Z, schedule, success. The job is green but the deep audit agent did NOT run:
  - `2026-12-27T06:44:30.2366576Z ##[warning]installed claude CLI has no 'code' subcommand (it cannot run 'claude code agent ... --input ...') - deep audit skipped this run`
  - `2026-12-27T06:44:30.2701944Z ##[notice]claude CLI cannot run the quant-performance-auditor-deep agent profile on this runner - writing placeholder result`
- `installed: 2.1.358 (Claude Code)` - npm installed the CLI, but this version no longer offers `claude code`,
  so the workflow falls through to a placeholder result and still exits 0.
- The workflow source itself carries the comment "audit-trail - a skipped audit looked like a green one every night",
  so the masking is known. An artifact `quant-auditor-deep-2026-12-27T06-44-30Z.zip` (331 bytes) is uploaded, i.e.
  the placeholder is the artifact.
- Not a false green in the log sense (the annotations are honest), but the badge says success while the audit
  produced nothing. Recommend either invoking the agent with the CLI's current syntax or making the placeholder
  visible as a non-success outcome.

## quick-guess-ml - 52179120788 - GREEN_VERIFIED
- Latest run 2026-12-27T22:10Z, schedule, success. Trained and then deliberately held:
  - `2026-12-27T22:12:36.7438356Z [QuickGuess] HOLD MODE ACTIVE on startup: accuracy 36.2% < 50% threshold`
  - `2026-12-27T22:12:36.7439505Z   Retraining from 384 resolved outcomes`
  - `2026-12-27T22:12:36.7440047Z   Retrain accuracy: 36.2% -> 36.2% (delta=+0.00% | HOLD MODE ACTIVE (accuracy < 50%))`
  - `2026-12-27T22:12:36.7440587Z [QuickGuess] Training complete`
  - `2026-12-27T22:12:36.7441341Z [QuickGuess] HOLD MODE - skipping predictions (accuracy below 50%)`
  - `2026-12-27T22:12:36.7441814Z Predictions: 0`
  - `2026-12-27T22:12:47.6591977Z Pushed successfully on attempt 1`
- 0 predictions is an honest guard-rail outcome, not a mask. But the model is stuck at 36.2% accuracy on 384
  resolved outcomes with zero delta after retraining - a real model-quality signal worth attention separately.

## rapid-validation-CLAUDECODE_Feb152026 - 52166389731 - GREEN_VERIFIED
- Latest run 2026-12-27T20:23Z, schedule, success. FTP deploy and server-side validation both real:
  - `2026-12-27T20:23:48.1834828Z Files deployed`
  - `2026-12-27T20:23:48.6292882Z Status: SUCCESS`
  - `2026-12-27T20:23:48.6293662Z Promoted: 14`
  - `2026-12-27T20:23:48.6293868Z Testing: 36`
  - `2026-12-27T20:23:48.6294067Z Eliminated: 23`
- Warning finding: the dashboard upload is a no-op because the asset is absent from the repo:
  `rapid_validation/dashboard_CLAUDECODE_Feb152026.html is not in the repository - nothing to upload for the dashboard`.
  The workflow treats that as a warning by design; the published dashboard URL is therefore stale or missing.

## realtime-challenge - 52179822975 - GREEN_VERIFIED
- Latest run 2026-12-27T22:16Z, schedule, success. Cycle ran, printed the ledger, pushed:
  - `2026-12-27T22:17:16.1407987Z | win rate | 33.0% |`
  - `2026-12-27T22:17:16.1408226Z | net PnL | **-$9,159.47** |`
  - `2026-12-27T22:17:16.1408495Z | return on book | **-91.595%** |`
  - `2026-12-27T22:17:16.1408737Z | mean net / trade | -0.2305% |`
  - `2026-12-27T22:17:16.1409031Z | exits | TARGET 305, STOP 509, TIME 378 |`
  - `Pushed successfully on attempt 1` after `hub-vintage-guard: OK` and `source-reversion-guard: OK`
- The workflow is healthy; the -91.6% return on book is strategy performance, not a workflow defect (STOP exits
  509 vs TARGET 305 is the visible cause).

## recommended-portfolio - 52175815011 - GREEN_VERIFIED (warning findings)
- Latest run 2026-12-27T21:42Z, schedule, success. Portfolio generated and pushed on attempt 1:
  - `2026-12-27T21:44:00.0911186Z   Loaded 62 open picks`
  - `2026-12-27T21:44:00.0913146Z   Got prices for 2/35 symbols`
  - `2026-12-27T21:44:00.0913353Z   58 picks within 2% of entry (fresh)`
  - `2026-12-27T21:44:00.0913626Z   BTC: $0  |  F&G: 16  |  Regime: BULL`
  - `2026-12-27T21:44:00.0915076Z   Saved to .../alpha_engine/data/recommended_portfolio.json`
  - `2026-12-27T21:44:00.0916002Z   1. ^ RENDERUSDT     Score:72.0 B  Size: 28.0%  PnL:n/a       R:R 3.5  [MEDIUM]`
- Warning findings (not masked - the script prints them):
  - price feed mostly dead: 2/35 symbols priced, `BTC: $0`. "within 2% of entry (fresh)" is computed off that
    thin price set, so freshness is weakly evidenced.
  - duplicate symbol in the next-best list: `^ HYPEUSDT Score:88.0 A` and `^ HYPEUSDT Score:72.0 B` appear as two
    separate rows.
  - `Binance Futures ping failed - BINANCE_FUTURES_DISABLED=True for this session` precedes the run.

## refresh-creator-updates - 52045813385 - NO-OP GREEN
- Latest run 2026-12-27T02:41Z, schedule, success - but no creator content was refreshed:
  - `2026-12-27T02:59:28.2424006Z ##[warning]Creator refresh skipped due upstream shared-host error (HTTP 500).`
  - `2026-12-27T02:59:28.2429950Z 50webs shared host returned a server-side error; marking non-fatal.`
- The green is an explicit non-fatal skip, not a hidden one: the warning is emitted. Still, the badge on this row
  evidences no work this run; the upstream 50webs host is the blocker.

## refresh-top-movies - 52154654663 - GREEN_VERIFIED
- Latest run 2026-12-27T18:46Z, schedule, success. Data committed and pushed:
  - `2026-12-27T18:47:24.4820943Z Push failed on attempt 1, backing off 3s...`
  - `2026-12-27T18:47:32.2031838Z Pushed successfully on attempt 2`
  - `47ce38495..c23813e45  HEAD -> main`
- Warning finding: `deploy-movieshows-all.yml is 'disabled_manually', not active - top-movies data was committed,
  but no MovieShows deploy was triggered. Re-enable that workflow in Actions if the deploy should run.`
- The retry message is not the verdict; the terminal line is `Pushed successfully on attempt 2`.

## regime-detector - 52125066403 - GREEN_VERIFIED
- Latest run 2026-12-27T14:46Z, schedule, success. Meta-labeler retrained, saved and posted to the API:
  - `2026-12-27T14:48:37.8995402Z 2026-12-27 14:48:37 [meta_labeler] INFO: Model saved to .../scripts/models/meta_labeler.json`
  - `2026-12-27T14:48:38.1121419Z 2026-12-27 14:48:38 [utils] INFO: POST update_meta_labeler: OK - {'ok': True, 'id': 72}`
  - `2026-12-27T14:48:38.1130124Z 2026-12-27 14:48:38 [meta_labeler] INFO: Training complete. Model ready for live filtering.`
  - `2026-12-27T14:47:44.6678277Z 2026-12-27 14:47:44 [utils] INFO: POST update_position_sizing: OK - {'ok': True, 'inserted': 9}`
  - `2026-12-27T14:47:44.6686179Z 2026-12-27 14:47:44 [position_sizer] INFO:   Algorithms sized: 9`
  - `2026-12-27T14:47:44.6687494Z 2026-12-27 14:47:44 [position_sizer] INFO:   Average position: 1.0%`
  - `2026-12-27T14:47:44.6688215Z 2026-12-27 14:47:44 [position_sizer] INFO:   Decaying algos:   0 / 9`
