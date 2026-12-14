# badge-only batch T184 — 2026-12-14T16:35Z (2026-12-14 11:28 EST)

Reviewer: hermes-deepseek-flash. Model: deepseek-chat.

Scope: continuation of the `verdict_note == 'parallel review: recent runs success'` walk (class of 146
rows in `data/workflows.json`), starting at `kalshi-snapshot` (cursor left by batch T183). Next cursor after
this batch: `ml-gatekeeper-train-ab`.

Every run id was resolved from that workflow's own `/actions/workflows/<file>/runs` endpoint (none
borrowed); every cited line was asserted as an exact substring of that run's ANSI-stripped log.
No `##[error]` or `Traceback` in any of the eight logs.

| slug | run | created (UTC) | verdict | cited line (runtime) |
|---|---|---|---|---|
| **kalshi-snapshot** | 49287858986 | 2026-12-14T12:37:20Z | **GREEN_VERIFIED** | `2026-12-14T12:38:08.4006733Z Wrote .../data/kalshi_snapshots/20261214T123808Z.json  markets=368  sport=all` |
| **live_trading** | 49331352876 | 2026-12-14T16:10:57Z | **GREEN_VERIFIED** | `2026-12-14T16:12:50.8869946Z TRADING BOT COMPLETE` |
| **live_trading_canada** | 49333557116 | 2026-12-14T16:21:01Z | **GREEN_VERIFIED** | `2026-12-14T16:22:11.2755296Z TRADING BOT COMPLETE - CANADA EDITION` |
| **macd-rsi-m048-shadow-daily** | 49178607818 | 2026-12-13T23:25:23Z | **GREEN_VERIFIED_WITH_WARNINGS** | `2026-12-13T23:27:14.4538305Z [shadow] generated 0 would-be pick(s)` |
| **mirror-site** | 49288138076 | 2026-12-14T12:38:55Z | **GREEN_VERIFIED** | `2026-12-14T13:00:11.0381263Z  Upload to torontoevent.net complete` |
| **ml-feedback-loop** | 49286682713 | 2026-12-14T12:30:45Z | **GREEN_VERIFIED_WITH_WARNINGS** | `2026-12-14T12:31:31.6417844Z system_a: {'status': 'no_data', 'samples': 0}` |
| **ml-feedback-retrain** | 49286172032 | 2026-12-14T12:27:53Z | **GREEN_VERIFIED_WITH_WARNINGS** | `2026-12-14T12:28:43.3812784Z Needs retrain: True (new_trades=2327, model_exists=False)` |
| **ml-forward-test** | 49291619389 | 2026-12-14T12:58:18Z | **GREEN_VERIFIED_WITH_WARNINGS** | `2026-12-14T13:02:15.6077974Z Found 0 model files` |

## The finding — the ML feedback chain is a set of green no-ops (issue #2304)

`ml-forward-test.yml` is titled "ML Forward Test 1745 Models" and runs 4x/day (1,235 total runs, all
success), but its precondition step always prints `Found 0 model files` (run 49291619389 at
`2026-12-14T13:02:15.6077974Z`; same in 49249109320, 49215943644, 49189682147) and emits
`##[warning]Too few models (0). Skipping forward test.` Both work steps are gated on
`if: steps.check.outputs.skip != 'true'`, so nothing runs.

Root cause measured on main: `.gitignore:258` is `ml_crypto_predictor/enhanced_models/models/*.joblib`
(comment at :256: "1,746 files, 3.6 GB on disk"), `git ls-tree -r main` shows 0 files under that dir, and
no workflow restores it (5 of 456 workflow files mention the path; the two trainers `git add ... models/ ...
|| true` nothing because the ignore wins; no actions/cache for the dir). `.gitignore:446`/`:514` also
ignore `enhanced_models/live_picks/`, so the commit step's `git add live_picks/` would stage nothing anyway.

Downstream, same tick: `ml-feedback-retrain` run 49286172032 prints `model_exists=False` and
`Last trained: 2026-12-14T00:47:49Z` on the same screen, saves `outcome_feedback_model.joblib`
(AUC 0.8425) and then commits only `feedback_data/*.json` (65d5713e6) — the model is discarded every 12h.
`ml-feedback-loop` run 49286682713 prints `{'status': 'no_data', 'samples': 0}` for all six monitors and
then fires `repository-dispatch` event-type `ml-retrain-triggered` because `ml_battleground/retrain_trigger.json`
is committed and re-added every run (37683fc46 = 1 insertion, that file only); no workflow declares an
`on: repository_dispatch` listener for that type (456 files scanned).

## Per-row notes

- **kalshi-snapshot** (49287858986, schedule): 368 sports markets written to `data/kalshi_snapshots/20261214T123808Z.json`, commit 7f699bce3 (1 file, +7122), pushed attempt 1; both repo guards OK.
- **live_trading** (49331352876, schedule): completed, Equity $10,000.00 / 0 positions / 0 trades; commit 38af981e pushed attempt 1; artifact uploaded. Binance fapi HTTP 451 geo-blocked on the runner and funding-rate calls fell back to okx (known, logged WARNING).
- **live_trading_canada** (49333557116, schedule): completed against COINBASE, 5 open positions, 0 trades; artifact uploaded; "No changes to commit" is the unchanged-results path (not a failure).
- **macd-rsi-m048-shadow-daily** (49178607818, schedule): OHLC fetch succeeded (no SKIP lines) but generate_signals returned 0 picks; shadow picks jsonl absent from the working tree; state on main still `last_update_utc 2026-06-06T02:30:43Z` (state updated only when picks > 0). Warning only.
- **mirror-site** (49288138076, schedule): lftp uploads to torontoevent.net and tdotevent.ca completed, fc/api/.env deployed to GoDaddy, mirror cache saved.
- **ml-feedback-loop** (49286682713, schedule): warning — see finding; all samples 0, dispatch every run to no listener.
- **ml-feedback-retrain** (49286172032, schedule): retrain real (9292 trades, AUC 0.8425) but model not committed; push OK on attempt 2 after a fetch-first reject.
- **ml-forward-test** (49291619389, schedule): warning — see finding; skip path every run.

Row verdicts in `data/workflows.json` are generator-owned and were not edited; the warning rows stay
GREEN_VERIFIED in the index pending #2304.

## Not done

- No code PR for #2304 (fix is a design choice: cache/artifact the models, un-ignore live_picks, fail loudly on 0 models, stop committing retrain_trigger.json, add a listener).
- No merges or reviews of PRs #2284 / #2278; no issue comments on #2302, #2300, #2297, #2296, #2293, #2292, #2290, #2289; #2303 untouched.
- `data/*.json` and tracker sheet not edited.
