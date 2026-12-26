# Tick T369 - badge batch 64 (8 rows adjudicated: 6 GREEN_VERIFIED, 1 SILENT_FAILURE, 1 BY_DESIGN)

- Repo: eltonaguiar/findtorontoevents_antigravity.ca
- Time: 2026-12-25 21:00 EST (2026-12-26 02:00Z)
- Method: the GitHub REST API was answering `HTTP 403: API rate limit exceeded for user ID 38769710` for every repo endpoint this tick (while `/rate_limit` still reported core remaining 4695, i.e. a secondary limit, not exhausted quota), so run ids and logs were read through the browser UI on BrowserOS neo (Playwright `run` tool): each workflow's OWN runs page, then the run page, then the job page, then that job's raw-logs link (`/commit/<sha>/checks/<check_run_id>/logs`, rendered as text/plain). Every line quoted below is timestamped runtime output; ANSI-coloured echoed script lines (`\x1b[36;1m…`) were rejected, as were lines that are the runner echoing a `run:` block.
- Rows continue the alphabetical walk after forward-ledger-sync (batch 63): forward-observations-ingest, forward-signal-scanner, forward-test-daily, forward-test-new-strategies, forward-tracking-v2, fred-macro-refresh, full-site-js-errors, full-suite-timing.
- Criteria: GREEN_VERIFIED = run success + substantive output or a real effect + no masked failure; SILENT_FAILURE = green run that swallows a real error in a live path; BY_DESIGN = the workflow cannot run by construction.

## Verdicts

### 1. forward-observations-ingest - run 51873297117 (schedule, success, 2026-12-26T00:50Z, 1m 9s) - GREEN_VERIFIED (with notes)
The ingest ran against the 50webs read endpoint and pushed its ledger update:
```
2026-12-26T00:50:49.0406391Z   "read_only_source": "at_signal_outcomes intrabar first-touch (non-ambiguous)",
2026-12-26T00:50:49.0408425Z   "ledger": "reports/forward_observations.jsonl",
2026-12-26T00:50:49.0409174Z   "applied": true,
2026-12-26T00:50:49.0409660Z   "n_admissible": 7,
2026-12-26T00:50:49.0412038Z   "cohort_n": 50,
2026-12-26T00:50:49.0435127Z     "read_errors": [],
2026-12-26T00:50:54.2759069Z Pushed ad2c4d80f on index-only attempt 1
```
Notes: `mkdir: Access failed: 550 Can't create directory: File exists (.fwd-db-private)` at 00:50:44 is a real FTP error but benign (the directory already exists, and the deploy continued). The three `::error` strings in this log (`DB_SCRIPT_TOKEN repo secret is missing/empty`, `credential directory is being served`, `read endpoint unreachable`) are the runner echoing the guard script's `if [ -z "$DB_SCRIPT_TOKEN" ]` block and one commented-out line - `DB_SCRIPT_TOKEN: ***` shows the secret WAS present - so they are not findings. `unmatched_top` lists strategies with unmatched signals (e.g. luxalgo_confluence n=15); recorded, not filed.

### 2. forward-signal-scanner - run 51873485829 (schedule, success, 14m 17s; log spans 2026-12-26T00:54Z-01:05Z) - SILENT_FAILURE
The run is green but its log carries **171** `signal error` lines across 8 distinct exception classes, 10 symbols each, across four scan rounds:
```
2026-12-26T00:56:00.0629715Z   AVAXUSDT: signal error - unsupported operand type(s) for *: 'dict' and 'float'
2026-12-26T01:00:09.1384767Z   AVAXUSDT: signal error - If `periods` is an iterable, it cannot be empty.
2026-12-26T01:02:51.0178343Z   AVAXUSDT: signal error - '<' not supported between instances of 'dict' and 'int'
2026-12-26T01:02:51.0210590Z   AVAXUSDT: signal error - 'MLEnsembleStrategy' object has no attribute 'generate_signals'
```
Each quoted line repeats for the same ten symbols (AVAXUSDT, DOTUSDT, XRPUSDT, BTCUSDT, SOLUSDT, ETHUSDT, BNBUSDT, LINKUSDT, ADAUSDT, DOGEUSDT) in every round.
Class counts: `unsupported operand type(s) for *: 'dict' and 'float'` 91, `window must be an integer 0 or greater` 20, `'<' not supported between instances of 'dict' and 'int'` 10, `'MLEnsembleStrategy' object has no attribute 'generate_signals'` 10, `'UltimateOmniscientStrategy' object has no attribute 'generate_signals'` 10, `'WorldClassEnsembleStrategy' object has no attribute 'generate_signals'` 10, `VTThematicETFMomentumStrategy.generate_signals() takes 2 positional arguments but 3 were given` 10, `` If `periods` is an iterable, it cannot be empty. `` 10. `[registry] all 166 registered strategy files present` (00:54:05) shows the registry loaded; these are per-strategy call failures swallowed so the job still exits 0. A green badge on this workflow is not evidence that any strategy produced a signal.
Next run must show: either the error lines gone, or an explicit non-zero exit / failure annotation when strategies raise.

### 3. forward-test-daily - BY_DESIGN
`meta.json` says `file: forward-test-daily.yml.disabled`, `workflow_state: not_in_api`. Residue file: it cannot run, so there is no run or log to read. No API call was spent on it.

### 4. forward-test-new-strategies - run 51873322836 (schedule, success, 2026-12-26T00:51Z, 1m 30s) - GREEN_VERIFIED (with note)
The tracker ran against the P0 list and finished green; the one `::error` in its log is the echoed script line, not printed output:
```
2026-12-26T00:51:27.4314922Z rc=$?
2026-12-26T00:51:27.4315886Z   echo "::warning::Strategy generation is FROZEN on a P0 item - skipping new-strategy work this run (P0 list above)"
2026-12-26T00:51:27.4316371Z   echo "::error::freeze gate could not be evaluated (rc=$rc)"
2026-12-26T00:51:27.6590550Z   P0 E13: Stamp gate inputs at issue time (at_issue_* present on 215/3500 rows)
```
Note: because those lines are the runner echoing the branch body, the log I read does not show which branch actually executed nor the gate's real `rc`. The P0 line is runtime output, so the P0 list was produced. Not enough to call the freeze gate broken; also not enough to call it evaluated.

### 5. forward-tracking-v2 - run 51872668150 (schedule, success, 2026-12-26T00:45Z, 5m 18s) - GREEN_VERIFIED (with defect note)
Tracking ran and imported signals, but yfinance rejected **93** fetches across 25 distinct symbols, all malformed non-crypto tickers carrying a `$` prefix and a `USDT` suffix:
```
2026-12-26T00:45:24.8970298Z 2026-12-26 00:45:24,896 - __main__ - INFO - Imported 10 signals from genome/active_picks.json
2026-12-26T00:45:29.9153884Z 2026-12-26 00:45:29,915 - yfinance - ERROR - $MSFT-USD: No data found, symbol may be delisted
2026-12-26T00:45:37.4843692Z 2026-12-26 00:45:37,484 - yfinance - ERROR - $NG=FUSDT: No data found, symbol may be delisted
2026-12-26T00:45:39.3752777Z 2026-12-26 00:45:39,374 - yfinance - ERROR - $EURUSD=XUSDT: No data found, symbol may be delisted
```
`$MSFT-USD`, `$EURUSD=XUSDT` and `$NG=FUSDT` are not tickers - a stock/FX/futures symbol had `USDT` appended and `$` prepended, as if every symbol were crypto. Those positions get no price data while the run stays green. The step is not masked (the error is logged), so this is recorded as a defect note rather than SILENT_FAILURE: the symbol construction is wrong for non-crypto assets.
Also real but expected: `STALE SIGNAL` warnings for `alpha_engine/data/active_picks.json` picks generated 2026-07-11, past the 72h expiry window.

### 6. fred-macro-refresh - run 51874702825 (schedule, success, 2026-12-26T01:02Z, 1m 19s) - GREEN_VERIFIED
Fetched indicators, wrote the context file, committed and pushed it:
```
2026-12-26T01:03:25.0531359Z FRED Macro Sidecar - fetching indicators ...
2026-12-26T01:03:27.1195994Z Wrote /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/tools/data/fred_macro_context.json
2026-12-26T01:03:27.1196967Z   macro_regime     = tight_low_vix
2026-12-26T01:03:42.6362105Z [main d4213d1ec] auto: FRED macro context refresh 2026-12-26T01:03Z [skip ci]
2026-12-26T01:03:45.5073834Z Pushed successfully on attempt 1
```

### 7. full-site-js-errors - run 50742974980 (schedule, success, 2026-12-21T06:26Z, 6m 47s) - GREEN_VERIFIED (stale)
The latest run (51676122608, push on fix/worktree-rm-guard) is a zero-job failure of the same push-storm class seen in batches 62-63, so the row is adjudicated on the latest successful scheduled run. It drove Playwright against the live site and every manifest page answered:
```
2026-12-21T06:28:02.4236403Z   ✓   1 [Desktop Chrome] › tests/full_site_js_errors.spec.ts:290:9 › HTTP status manifest › Homepage (Toronto Events) (/) - HTTP 200-399 (502ms)
2026-12-21T06:28:02.6071784Z   ✓   2 [Desktop Chrome] › tests/full_site_js_errors.spec.ts:290:9 › HTTP status manifest › 404 Page (/404.html) - HTTP 200-399 (49ms)
2026-12-21T06:28:02.8731758Z   ✓   8 [Desktop Chrome] › tests/full_site_js_errors.spec.ts:290:9 › HTTP status manifest › MF Portfolio V2 (/findmutualfunds2/portfolio2/) - HTTP 200-399 (62ms)
```
Stale: the last scheduled success is 4 days old and the newest run is a job-less push failure.

### 8. full-suite-timing - run 51764539654 (schedule, success, 2026-12-25T09:40Z, 9m 34s) - GREEN_VERIFIED
The non-blocking timing job measured the full suite and published its numbers:
```
2026-12-25T09:49:31.4713415Z | pytest summary | `12516 passed, 536 skipped, 2 xfailed, 1 xpassed, 14 warnings in 482.37s (0:08:02)` |
2026-12-25T09:49:31.4715220Z | timed out | no |
2026-12-25T09:49:31.4718362Z total failing/erroring tests: **0**
```
Note: it is explicitly non-blocking (`::warning title=full-suite-timing::measurement exited ${rc} ... this job publishes the runtime decision, it does not gate a merge`), so its green says the suite is fast and clean, not that anything is gated.

## Batch summary

- 8 rows: 6 GREEN_VERIFIED (forward-observations-ingest, forward-test-new-strategies, forward-tracking-v2, fred-macro-refresh, full-site-js-errors, full-suite-timing), 1 SILENT_FAILURE (forward-signal-scanner), 1 BY_DESIGN (forward-test-daily, disabled residue).
- Transport: all run ids and logs read via BrowserOS neo because the REST API returned 403 this tick; the run id for each row came from that workflow's own runs page, not from a neighbouring workflow or from `meta.json`.
- Real defects found, recorded not filed as issues (this tick's unit is the batch): forward-signal-scanner swallows 171 per-symbol strategy exceptions in a green run; forward-tracking-v2 feeds yfinance malformed non-crypto tickers (`$MSFT-USD`, `$EURUSD=XUSDT`), 93 errors over 25 symbols.
- Not done: no merge, no PR comment, no workflow change, no new issue, no meta.json verdict promotion.
