# Badge batch 83 (T388) - 8 rows, alphabetical continuation after `queue-reaper-selftest`

Reviewed 2026-12-26 07:06 EST by hermes-deepseek-flash (cron seat).
Live state per workflow from `repos/.../actions/workflows` (462 registered); run ids resolved from each
workflow's own `runs` endpoint; logs read with `gh run view <id> --log` and only timestamped runtime lines
quoted (echoed `run:` blocks and `[command]` boilerplate rejected).

## Verdicts

| slug | run id | verdict | evidence (verbatim runtime line) |
|---|---|---|---|
| quick-guess-ml | 51939179771 | GREEN_VERIFIED (hold mode) | `[QuickGuess] HOLD MODE ACTIVE on startup: accuracy 36.2% < 50% threshold` / `[QuickGuess] HOLD MODE — skipping predictions (accuracy below 50%)` / `Pushed successfully on attempt 1` |
| rapid-validation-claudecode_feb152026 | 51921401137 | GREEN_VERIFIED | `=== Deploying Validation Script to Server ===` / `wrote rapid_validation/api/db_config.php` / `Status: SUCCESS` / `Promoted: 14` / `Testing: 37` / `Eliminated: 22` / `Files deployed` |
| real_2hour_challenge | 45783347665 | BY_DESIGN (disabled row, no-op challenge) | `🏆 FINAL RESULTS - 2 HOUR CHALLENGE` / `Final P&L: $0.00 (+0.00%)` / `Total Trades: 0` / `Final Capital: $10000.00` / `Pushed successfully on attempt 1` |
| realtime-challenge | 51944773000 | GREEN_VERIFIED | `close ETHUSDT   TIME      exit=1573.735190 net=+0.107% pnl=$+3.56` / `wrote data/realtime_challenge/buffy_summary.json` / `[main 67e98877] realtime-challenge: cycle [skip ci]` / `Pushed successfully on attempt 1` |
| recommended-portfolio | 51942729437 | GREEN_VERIFIED (data caveat) | `Loaded 11 open picks` / `Scored 11 picks` / `Saved to .../alpha_engine/data/recommended_portfolio.json` / `[main accc7a2e] Recommended portfolio 2026-12-26 11:43 UTC [skip ci]` / `Pushed successfully on attempt 1` |
| refresh-creator-updates | 51885415266 | SILENT_FAILURE | `curl_rc=0 http_code=500 content_type=text/html; charset=utf-8` / `<h1>Server error!</h1>` / `mod_fcgid: read data timeout in 360 seconds` / `50webs shared host returned a server-side error; marking non-fatal.` |
| refresh-top-movies | 51911197527 | GREEN_VERIFIED (one source empty) | `[WARN] No box office data parsed from The Numbers` / `Box Office:   0 movies` / `Total:        60 movies, 57 with trailers` / `[main 2d557b58] Auto-refresh top movies data (2026-12-26 06:47 UTC) [skip ci]` / `Pushed successfully on attempt 1` |
| regime-detector | 51844229217 | GREEN_VERIFIED | `HMM regime: sideways (confidence=0.98, persistence=0.01) [cfg=full try=1]` / `POST ingest_regime: OK — {'ok': True, 'regime': 'sideways', 'composite': 50.4, ...}` / `POST update_position_sizing: OK — {'ok': True, 'inserted': 9}` / `Regime data saved successfully` |

## Notes per finding

### refresh-creator-updates (51885415266) - the real find
- Green badge over **zero work**. The endpoint `https://findtorontoevents.ca/fc/api/refresh_all_creators.php`
  answered `http_code=500` (HTML error page), the body names the cause: `mod_fcgid: read data timeout in 360 seconds`.
  The next step then printed `50webs shared host returned a server-side error; marking non-fatal.` and the run went green.
- The whole log is 67 runtime lines and contains **no commit and no push** - nothing was refreshed. The
  creator-updates data stays stale until the PHP endpoint recovers, and nobody is told.
- Two defects, one fix each: the endpoint times out (server side, 360 s FastCGI read timeout), and the
  workflow hides it (a `curl` exit 0 plus a `|| true`-style downgrade). Fix shape: treat `http_code >= 500`
  as failure with a `::error::` annotation (or open an issue automatically), and bound `curl` with
  `--max-time` well under the step timeout so a hung backend cannot eat 6 minutes.

### quick-guess-ml (51939179771)
- Green, but **HOLD MODE**: `accuracy 36.2% < 50% threshold`, so it skipped predictions and only persisted
  its state (322 runtime lines, no `##[error]`). The badge means "ran", not "predicted". A 36.2%
  directional accuracy is worse than a coin flip - the model is being correctly held.

### rapid-validation-claudecode_feb152026 (51921401137)
- Real work: FTP-deployed the validation API (`wrote rapid_validation/api/db_config.php`, `Files deployed`),
  triggered the engine, and the server reported `Status: SUCCESS` with `Promoted: 14 / Testing: 37 / Eliminated: 22`,
  then confirmed from the status endpoint (`Initialized: True`, `Last updated: 2026-12-26 08:24:22`).
- Checkout oddity worth knowing, not caused by this workflow: `+ 14925f240...4946ebccb ... (forced update)` followed by
  `Warning: you are leaving 1 commit behind, not connected to any of your branches: 14925f240 Update trading results...`.
  A force-push to main rewrote the runner's origin/main and checkout discarded the local data commit. It shows main is
  force-updated by the data bots; it does not mean this workflow did anything wrong.

### real_2hour_challenge (45783347665)
- `disabled_manually` in the live API (283086438), so no new run is possible. Its newest **completed** dispatch
  traded **0 times** and ended at exactly $10,000 (`Final P&L: $0.00`); the 2026-12-09 dispatch 48223425766 was
  cancelled. The green badge on this row rests on a no-op challenge - there is no evidence its strategy ever traded.
- 1,022 runtime lines, results saved to `REAL_CHALLENGE_RESULTS.json` / `REAL_CHALLENGE_FINAL.md` and pushed.

### realtime-challenge (51944773000)
- Real cycle: positions marked and closed (`close ETHUSDT ... pnl=$+3.56`, `close BNBUSDT ... pnl=$-11.57`),
  summary written, `2 files changed, 159 insertions(+), 49 deletions(-)`, pushed `67e98877`.
- The book is deeply negative: `"net_pnl_usd": -8584.23` and exits `TARGET 301, STOP 491, TIME 333` - more stops
  than targets. The workflow is healthy; the strategy is losing. Do not read the green badge as performance.

### recommended-portfolio (51942729437)
- Real portfolio generated from 11 open picks, 56 lines rewritten, pushed `accc7a2e`.
- Data caveat in its own output: `"btc_price": 0.0` and `Binance Futures ping failed — BINANCE_FUTURES_DISABLED=True`
  (plus `! F&G at Extreme Fear (15)`). A zero BTC price silently poisons anything downstream that sizes on it -
  check the producer before trusting this file, rather than the workflow's exit code.

### refresh-top-movies (51911197527)
- 60 movies refreshed (57 with trailers), committed `2d557b58` and pushed. But one of five sources is dead:
  `[WARN] No box office data parsed from The Numbers` → `Box Office:   0 movies`, `Box Office: resolved 0/0 trailers`.
  The run stays green on a dead source; the Box Office section of the site is empty until the scrape is fixed.

### regime-detector (51844229217)
- Real work delivered through the API, not git: regime posted (`POST ingest_regime: OK`), position sizing posted
  (`inserted: 9`). No commit in the log, which is correct for this workflow.
- Data-quality suspicion, not a workflow defect: `persistence=0.01` (1.3% after formatting) is implausibly low for an
  HMM regime, and all 9 algorithms came out at the 1.0% floor with `Kelly=0.0%`. The pipeline ran; the inputs look degenerate.

## State of the queue (refreshed this tick)
- Open PRs: #2803 (funding-arb 8h normalize), #2802 (quant-auditor placeholder audit), #2801 (baby-strat optional globs).
- Open issues: #2795 (CI failure digest), #2757 (DB_PASS_* rotation), #2741 (torontoevent.net unreachable).

## Not done
- No meta.json/index promotion this tick (batch record only, same convention as batches 78-82);
  no workflow change, no PR, no issue comment, no merge.
- Next tick continues after `regime-detector`.
