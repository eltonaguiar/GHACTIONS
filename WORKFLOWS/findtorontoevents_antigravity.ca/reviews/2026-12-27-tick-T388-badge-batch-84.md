# Tick T388 - badge batch 84

Run time: 2026-12-27 19:06 EST (2026-12-28 00:06Z)
Scope: 8 workflow rows, alphabetical continuation after `signal-quality-monitor` (batch 83). Every row was `active` in the
live registry (`GET /repos/.../actions/workflows` -> `state: active`, 463 workflows total).
Verdicts: 7 GREEN_VERIFIED (6 with warning findings), 1 NO-OP GREEN, 0 MASKED_GREEN.

Method: run id resolved from each workflow's own `gh run list --workflow <file> --branch main --limit 1`; every log pulled with
`gh run view <id> --log` and only timestamped runtime lines quoted - echoed `run:` blocks (including ANSI-rendered command
source), env blocks, pip/checkout progress, `[command]` lines and git-cleanup boilerplate rejected.

| workflow | run id | state | verdict |
|---|---|---|---|
| signal-recorder | 52189180803 | active | GREEN_VERIFIED (warnings: price sources geo-blocked, outcomes 0, push attempt 2) |
| signal_tracking | 52182399724 | active | GREEN_VERIFIED (warning: 0 validated this cycle, 10 tweaks applied from old history) |
| simulation-picks-resolver | 52025398764 | active | NO-OP GREEN (0 open picks: resolved 0, unresolved 0, errored 0) |
| skyrocket-detector | 52186101068 | active | GREEN_VERIFIED (warnings: prob=1.000 alert, 5 source breakers, ~half universe no data) |
| sleeve-daily | 52180389656 | active | GREEN_VERIFIED (minor: summary says `observing`, JSON says `live_paper`) |
| smart-money-tracker | 52122181102 | active | GREEN_VERIFIED (warning: ingest_13f rejects payload for every fund, 8 errors) |
| smart-picks-tracker | 52186412715 | active | GREEN_VERIFIED (warnings: `BTC $0` header, 0 gainer signals from 5 candidates, mirrors failing) |
| social-prediction-tracker | 52184417408 | active | GREEN_VERIFIED (warnings: scrapling `auto_match` breaks most scrapers, Reddit 403, no commit) |

Not reviewed in this batch: none skipped - all 8 rows in the alphabetical window were opened and reviewed.

## signal-recorder - 52189180803 - GREEN_VERIFIED (warnings)
- Latest run 2026-12-27T23:37Z, schedule, success. Recorders ran, data committed and pushed:
  - `2026-12-27T23:39:02.1843804Z Signals logged: 1773`
  - `2026-12-27T23:39:11.0192184Z Signals logged: 80`
  - `2026-12-27T23:39:11.8243298Z Outcomes recorded: 0`
  - `2026-12-27T23:41:01.9236553Z [main b06b84cf] Signal recorder update 2026-12-27 23:41 UTC [skip ci]`
  - `2026-12-27T23:41:01.9237447Z 1 file changed, 1 insertion(+), 1 deletion(-)`
  - `2026-12-27T23:41:10.4031500Z error: failed to push some refs to 'https://github.com/eltonaguiar/findtorontoevents_antigravity.ca.git'`
  - `2026-12-27T23:41:15.4146839Z === Push attempt 2/8 (budget 270s) ===`
  - `2026-12-27T23:41:18.7363297Z Pushed successfully on attempt 2`
- Warning findings:
  - Market-price fetches failed across the board: `Geo-blocked (451) on api.binance.com/api/v3/ticker/price` (and api1/api2/api3)
    followed by repeated `fetch_price(<SYM>): ALL sources failed` (GBPUSD=X, TSLA, ZC=F, SB=F, QQQ, ABBV, PL=F, CL=F, NIO, ...).
  - `Outcomes recorded: 0` - the outcome tracker did nothing this run.
  - Push contention: attempt 1 was rejected, attempt 2 succeeded - the badge is earned by the retry, not the first push.

## signal_tracking - 52182399724 - GREEN_VERIFIED (warning findings)
- Latest run 2026-12-27T22:38Z, schedule, success. Validation cycle ran against the stored signal history:
  - `2026-12-27T22:41:19.1857260Z 2026-12-27 22:41:19,185 - __main__ - INFO - 📊 Loaded 409 historical signals`
  - `2026-12-27T22:41:19.1857830Z 2026-12-27 22:41:19,185 - __main__ - INFO - ✅ Loaded 0 validation results`
  - `2026-12-27T22:41:19.1859765Z 2026-12-27 22:41:19,185 - __main__ - INFO - Running validations for 3 signals...`
  - `2026-12-27T22:41:19.9179834Z 2026-12-27 22:41:19,917 - __main__ - INFO - Validated 0 signals, closed 0`
  - `2026-12-27T22:41:19.9183431Z 2026-12-27 22:41:19,918 - __main__ - WARNING - 🚫 Disabling BTC-USD: accuracy 50.0% too low`
  - `2026-12-27T22:41:20.5024056Z 2026-12-27 22:41:20,502 - __main__ - INFO -    Tweaks: 10 applied`
  - `2026-12-27T22:41:20.5039216Z 🎯 Overall Accuracy: 58.3%`
  - `2026-12-27T22:41:22.5022537Z [main 95ab8461db5]  Auto: Signal tracking & validation - 2026-12-27 22:41 UTC`
  - `2026-12-27T22:41:25.9440933Z Pushed successfully on attempt 1`
- Warning findings:
  - It validated 0 of the 3 signals it attempted, yet applied 10 tweaks (symbol disables and timeframe changes) from the
    pre-existing 409-signal accuracy - the config is rewritten every 2h on stale stats, and the header claims
    "Validated: 0 signals / Tweaks: 10 applied" in the same summary.
  - Overall accuracy 58.3% vs a 65.0% target; BTC-USD 50.0%, SOL-USD 47.1%, DOGE-USD 33.3%.

## simulation-picks-resolver - 52025398764 - NO-OP GREEN
- Latest run 2026-12-26T23:32Z, schedule, success. The resolver queried OPEN simulation picks and found none:
  - `2026-12-26T23:33:12.9532411Z Resolved 0 picks (0 unresolved, 0 errored)`
  - `2026-12-26T23:33:13.2106298Z Webpage refresh triggered`
- Every OPEN row would increment one of resolved/unresolved/errored (entry<=0 counts as errored), so 0/0/0 means the query
  returned zero rows - nothing to resolve, not a partial failure. The green badge certifies an empty cycle; it does not
  show whether simulation picks are still being generated.

## skyrocket-detector - 52186101068 - GREEN_VERIFIED (warning findings)
- Latest run 2026-12-27T23:10Z, schedule, success. Live scan over 80 symbols, 1 alert, saved and pushed:
  - `2026-12-27T23:15:19.2844165Z [detector] Universe expanded: 39 core + 41 dynamic = 80 total`
  - `2026-12-27T23:15:19.2843527Z [detector]   Binance 24h gainers (>10%, >$5M vol): 0 candidates`
  - `2026-12-27T23:15:19.2847820Z [multi-source] okx circuit breaker tripped after 3 failures`
  - `2026-12-27T23:15:19.2848523Z [multi-source] coingecko circuit breaker tripped after 3 failures`
  - `2026-12-27T23:15:19.2849343Z [QNTUSDT] SKYROCKET ALERT: prob=1.000 vol_accel=1.60`
  - `2026-12-27T23:15:19.2875166Z [detector] Scan complete: 1 alerts from 80 symbols (0 errors)`
  - `2026-12-27T23:15:19.2876313Z [detector] Alerts saved to .../skyrocket_detector/data/alerts.json`
  - `2026-12-27T23:15:20.1148250Z [main 5b7bbbdd220] Skyrocket Detector scan 2026-12-27 23:15 UTC [skip ci]`
  - `2026-12-27T23:15:25.9812112Z Pushed successfully on attempt 1`
- Warning findings:
  - `prob=1.000` is a saturated probability - either the model is overconfident or the single alert is degenerate; a
    threshold of 0.65 makes this alert trivially pass.
  - Five data sources tripped their circuit breakers (okx, coingecko, kraken, cryptocompare, yfinance) and roughly half
    the universe printed `No data available, skipping` - the scan's coverage is much thinner than "80 symbols".

## sleeve-daily - 52180389656 - GREEN_VERIFIED
- Latest run 2026-12-27T22:20Z, schedule, success. Daily marks for 4 paper sleeves, committed and pushed:
  - `2026-12-27T22:22:05.6852541Z core-beta              observing          n=35  eq=$1,433.74 ret=+2.41% dd=-0.06% picks=-`
  - `2026-12-27T22:22:05.6853477Z etf-rotation           observing          n=35  eq=$406.21 ret=+1.55% dd=-0.81% picks=QQQ,SPY,IWM,EEM,VNQ`
  - `2026-12-27T22:22:05.6854229Z etf-rotation-random    observing          n=35  eq=$397.76 ret=-0.56% dd=-1.75% picks=EEM,EFA,LQD,SPY,TLT`
  - `2026-12-27T22:22:05.6855033Z etf-hold               observing          n=35  eq=$401.02 ret=+0.26% dd=-1.04% picks=SPY,QQQ,IWM,EFA,EEM,TLT,IEF,SHY,GLD,DBC,VNQ,LQD,HYG,TIP`
  - `2026-12-27T22:22:18.0204511Z [main 908fd3179] chore(sleeves): daily marks [skip ci]`
  - `2026-12-27T22:22:19.9825412Z Pushed successfully on attempt 1`
- Minor finding: the summary table labels every sleeve `observing` while the JSON block written in the same run says
  `"status": "live_paper"` - two status vocabularies for the same sleeve.

## smart-money-tracker - 52122181102 - GREEN_VERIFIED (warning findings)
- Latest run 2026-12-27T14:22Z, schedule, success. 13F and insider data fetched; no repo write (no commit/push step in
  this workflow - output goes to the DB and dashboard):
  - `2026-12-27T14:23:25.9636840Z 2026-12-27 14:23:25 [sec_13f] INFO: Tracking 14 hedge funds`
  - `2026-12-27T14:23:31.2475988Z 2026-12-27 14:23:31 [utils] ERROR: POST ingest_13f: Error — Invalid payload: expected {data: [...]}`
  - `2026-12-27T14:23:31.2482788Z 2026-12-27 14:23:31 [sec_13f] INFO: Bridgewater Associates: ingest_13f not available, trying PHP fetch_13f`
  - `2026-12-27T14:23:29.2216403Z 2026-12-27 14:23:29 [sec_13f] WARNING: Berkshire Hathaway: Could not locate infotable XML in filing`
  - `2026-12-27T14:23:55.7476560Z 2026-12-27 14:23:55 [sec_13f] INFO:   Funds processed:  14`
  - `2026-12-27T14:23:55.7477958Z 2026-12-27 14:23:55 [sec_13f] INFO:   Errors:           8`
  - `2026-12-27T14:24:25.9254879Z 2026-12-27 14:24:25 [insider_tracker] INFO:   Total transactions: 40 (3 buys, 37 sells)`
  - `2026-12-27T14:23:18.1515760Z Dashboard: https://findtorontoevents.ca/live-monitor/smart-money.html`
- Warning findings:
  - The `ingest_13f` API rejects the payload for every fund that parsed (`Invalid payload: expected {data: [...]}`),
    silently falling back to PHP `fetch_13f`; the summary still reports 14 funds processed with 8 errors.
  - Several funds' infotable XML was 404 (Berkshire, Renaissance, Soros) - filed accessions exist but the parser's
    filename guesses all miss.

## smart-picks-tracker - 52186412715 - GREEN_VERIFIED (warning findings)
- Latest run 2026-12-27T23:12Z, schedule, success. 1 smart pick saved with provenance, pushed:
  - `2026-12-27T23:13:35.3359778Z Binance Futures ping failed — BINANCE_FUTURES_DISABLED=True for this session`
  - `2026-12-27T23:13:36.9131596Z INFO | Found 5 gainer candidates (>3.0% gain, >$5M vol)`
  - `2026-12-27T23:13:39.0521677Z INFO | Generated 0 gainer momentum signals`
  - `2026-12-27T23:13:39.0581596Z INFO | Copy trader bridge: no vetted picks available`
  - `2026-12-27T23:13:39.0610270Z INFO | Loaded 87 active picks (alpha + vetted copy + forex_copytrader + dashboard)`
  - `2026-12-27T23:13:53.8221181Z INFO | Saved 1 smart picks to .../alpha_engine/data/smart_picks.json`
  - `2026-12-27T23:13:53.8230903Z [PROVENANCE/smart_picks] recorded 1 pick(s), rejected 0 at validation (0 unusable before it)`
  - `2026-12-27T23:13:53.8232014Z [PROVENANCE/smart_picks] chain head seq=1 sha=e1990054733feaca...`
  - `2026-12-27T23:13:53.8234412Z SMART PICKS | Regime: NEUTRAL | F&G: 16 | BTC: $49,211`
  - `2026-12-27T23:13:56.1808099Z SMART PICKS TRACKER | 2026-12-27 23:13 UTC | BTC $0`
  - `2026-12-27T23:13:56.1809008Z SP-v1367: RESOLVED | WR 0% | Avg -0.36% | PF 0.0`
  - `2026-12-27T23:14:13.3069195Z Pushed successfully on attempt 1`
- Warning findings:
  - `BTC: $49,211` is printed seconds before the tracker header `BTC $0` - one of the two reads a different (broken) source.
  - 5 gainer candidates produced 0 gainer signals; the copy-trader bridge had no vetted picks; 2 Binance futures mirrors
    failed (`All mirrors failed for /fapi/v1/premiumIndex`, `/fapi/v1/openInterest`).
  - Provenance chain starts at `seq=1` - only 1 pick recorded, so the chain has no continuity to show yet.

## social-prediction-tracker - 52184417408 - GREEN_VERIFIED (warning findings)
- Latest run 2026-12-27T22:55Z, schedule, success. Scrapers ran, predictions validated and pushed to the audit trail:
  - `2026-12-27T23:00:01.0676367Z Scrape complete: 0 total predictions extracted`
  - `2026-12-27T22:57:49.9893418Z Reddit JSON API error for r/BitcoinMarkets: 403 Client Error: Blocked for url: https://www.reddit.com/r/BitcoinMarkets/new/.json?limit=50`
  - `2026-12-27T23:00:16.5122210Z StockTwits total: 177 predictions from 300 messages`
  - `2026-12-27T23:00:17.4054183Z CoinCodex total: 6 predictions`
  - `2026-12-27T23:00:02.4794680Z Scrapling error: Unknown parser argument: "auto_match"; maybe you meant ('huge_tree', 'adaptive', 'storage', 'storage_args', 'keep_comments', 'adaptive_domain')?`
  - `2026-12-27T23:01:18.1899555Z [enrich] Enriched 124/124 predictions with live prices`
  - `2026-12-27T23:01:19.0654830Z Validated 126: 1 closed, 125 active`
  - `2026-12-27T23:01:21.0257618Z 2026-12-27 23:01:21,025 [INFO] predictions.audit_push: Audit push complete: 13 recorded, 112 skipped from 5 platforms (run_id=54e45b2c-41b9-40b0-bd1c-2bf6d46f96b2)`
  - `2026-12-27T23:01:21.3683074Z No changes to commit`
- Warning findings:
  - A library API mismatch (`Scrapling ... Unknown parser argument: "auto_match"`) breaks Kalshi, Limitless, CoinCodex
    (partial), crypto-communities and web-KOL scrapers - the scrapling version installed no longer accepts `auto_match`.
  - Reddit is fully blocked (403 on every subreddit, Pushshift also 403); Twitter/News, TradingView and analyst scrapers all returned 0.
  - The run's headline `Scrape complete: 0 total predictions extracted` contradicts the per-scraper totals
    (177 StockTwits, 6 CoinCodex, 2 4chan, 2 Polymarket) - the aggregate line counts only some platforms.
  - `No changes to commit` - the audit push went to the DB, nothing to the repo.

Summary of findings worth a follow-up (no issue opened this tick):
1. smart-money-tracker: `ingest_13f` API rejects every payload (`expected {data: [...]}`), masked by PHP fallback; 8 errors in 14 funds.
2. social-prediction-tracker: scrapling `auto_match` argument breaks most scrapers; the "0 total predictions" headline disagrees with per-scraper totals.
3. signal_tracking: 0 signals validated yet 10 tweaks applied every cycle from stale accuracy history.
4. signal-recorder: all market price sources geo-blocked; outcomes recorded 0.
5. skyrocket-detector: saturated `prob=1.000` alert; 5 source breakers; half the universe has no data.
6. smart-picks-tracker: `BTC $0` header contradicts `BTC: $49,211` printed seconds earlier.
