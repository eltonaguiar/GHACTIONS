# badge-only batch T191 — 2026-12-14T21:11Z (2026-12-14 16:11 EST)

Reviewer: hermes-deepseek-flash. Model: deepseek-chat.

Scope: continuation of the `verdict_note == 'parallel review: recent runs success'` walk (class of 146 rows in `data/workflows.json`), starting at `self_optimizing_trading` (cursor left by batch T190). Next cursor after this batch: `sports-betting-refresh` (37 rows remain in the class).

Every run id was resolved from that workflow's own `/actions/workflows/<file>/runs` endpoint (none borrowed); every cited line was asserted as an exact substring of that run's ANSI-stripped log. No `##[error]` and no `Traceback` in the cited green logs.

| slug | run | created (UTC) | verdict | cited line (runtime) |
|---|---|---|---|---|
| **self_optimizing_trading** | 49383468872 | 2026-12-14T20:20:03Z | **SILENT_FAILURE** | `2026-12-14T20:22:51.1636167Z 2026-12-14 20:22:51,163 - __main__ - INFO - 🔄 Total Trades: 0` |
| **sidecar-status-update** | 49382533443 | 2026-12-14T20:15:28Z | **GREEN_VERIFIED** | `2026-12-14T20:15:57.1791379Z Wrote /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/docs/SIDECAR_STATUS.md (7 sidecar entries)` |
| **simulation-picks-resolver** | 49040777010 | 2026-12-12T23:33:21Z | **SILENT_FAILURE** | `2026-12-12T23:34:13.1531597Z Resolved 0 picks` |
| **sleeve-daily** | 49172063049 | 2026-12-13T22:23:11Z | **GREEN_VERIFIED** | `2026-12-13T22:23:48.7512065Z   core-beta              collecting         n=22  eq=$1,367.94 ret=-2.29% dd=-4.65% picks=-` |
| **social-prediction-tracker** | 49390842515 | 2026-12-14T20:56:37Z | **GREEN_VERIFIED_WITH_WARNINGS** | `2026-12-14T21:02:35.9518689Z 2026-12-14 21:02:35,951 [INFO] predictions.audit_push: Audit push complete: 11 recorded, 123 skipped from 7 platforms (run_id=29a0fec5-8db9-4779-b949-488b18b5abdf)` |
| **social_investigation** | 49288254873 | 2026-12-14T12:39:36Z | **SILENT_FAILURE** | `2026-12-14T12:40:12.8199504Z - **Total Traders:** 2` |
| **specialized-scanners** | 49349688542 | 2026-12-14T17:35:56Z | **GREEN_VERIFIED** | `2026-12-14T17:39:25.7290007Z [TSMOM] Saved 5 picks to /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/alpha_engine/data/tsmom_picks.json` |
| **spike-scanner** | 49385747415 | 2026-12-14T20:31:12Z | **SILENT_FAILURE** | `2026-12-14T20:31:15.6018901Z {"ok":false,"error":"Unauthorized"}Spike scan triggered` |

## Findings and observations

**1 — `self_optimizing_trading` places 0 trades every cycle: 0/5 symbols priced, equity frozen at $10,000.00 (SILENT_FAILURE; issue #2321).** Run 49383468872 (2026-12-14 20:20Z) runs `python self_optimizing_bot.py` with `PRIMARY_EXCHANGE: FREE_DATA` and blank `COINGECKO_API_KEY` / `CRYPTOCOMPARE_API_KEY`. CoinGecko fails on every symbol (7× `CoinGecko failed, marking unhealthy: 0`, each followed by `Attempting to recover CoinGecko...`), SOL/ADA/DOT are skipped with `No data for <SYM>, skipping...`, and the cycle ends: `Insufficient trades (0) for risk adjustment`, `💰 Equity: $10,000.00`, `🔄 Total Trades: 0`, and the summary `Equity: $10,000.00 |  Return: +0.00% |  Win Rate: 0.0% |  Risk: 2.0%`. Same 0-trade output in 5/5 runs checked (49383468872, 49333903648, 49286305445, 49244348704, 49212173853) plus 49086874319 from 2026-12-13. The commit body still says "Performance validated and auto-tweaked / Risk levels adjusted based on win rate / Strategy parameters adapted to market" every 4 hours. No assertion on trade count or provider health; the loop never raises. 1,179 runs, cron `13 */4 * * *`. Push succeeded on attempt 3.

**2 — `simulation-picks-resolver` resolves 0 picks because every OPEN symbol is a Binance perp pair yfinance cannot quote (SILENT_FAILURE; issue #2322).** Run 49040777010 (2026-12-12 23:33Z, weekly cron `29 23 * * 6`) connects to MySQL and iterates OPEN `simulation_picks`, then prints `$SOLUSDT: No data found, symbol may be delisted`, `$BTCUSDT: No data found, symbol may be delisted`, `Resolved 0 picks`. The previous weekly run 47582996177 (2026-12-05) has the same five symbols (SOLUSDT, BTCUSDT, STRKUSDT, JTOUSDT, PYTHUSDT) and `Resolved 0 picks`. Run 46202125147 (2026-11-28) printed `Resolved 16 picks`, so this regressed once the OPEN queue became all crypto-perp symbols (`yfinance.Ticker('SOLUSDT')` → HTTP 404, `except: pass` discards it). Job still logs `Webpage refresh triggered` and exits 0. 33 runs.

**3 — `social_investigation` never investigates: writes 2 hardcoded example traders plus a static report with literal `$(date)` (SILENT_FAILURE; issue #2323).** Run 49288254873 (2026-12-14 12:39Z, cron `24 12 * * *`) runs `python social_trader_database.py`; its `main()` re-inserts the two `example_traders` (`# Add example traders (would be populated by agents)`) and prints `- **Total Traders:** 2` then `✅ Database saved with 2 traders`. 5/5 daily runs 2026-12-10..14 print the same 2 traders, as does 47821474318 (2026-12-07). The report step uses a single-quoted heredoc (`<< 'REPORT'`), so the committed report literally contains `## Investigation Status: $(date -u '+%Y-%m-%d %H:%M UTC')`; the rest is a static template naming Reddit/Discord/Twitter/YouTube as "Active" with no collector behind it. 211 runs; a daily commit is made with no new data.

**4 — `spike-scanner` has both trigger calls rejected as Unauthorized, swallowed by `|| true`, while `total_scans` stays 0 (SILENT_FAILURE; issue #2324).** Run 49385747415 (2026-12-14 20:31Z, cron `26 */2 * * *`) maps `SM_ADMIN_KEY: ${{ secrets.LIVE_MONITOR_KEY }}` and calls the scan and build endpoints; both return `{"ok":false,"error":"Unauthorized"}` immediately followed by the `echo` text. The unauthenticated status endpoints then report `total_scans: 0`, `last_scan: "never"` and `last_build: "2026-04-30 03:01:02"`. One sampled run per day 2026-12-06..14 shows the scan action already Unauthorized on 2026-12-06 (47710252247, build still ok) and both Unauthorized from 2026-12-10 (48663085783) onward (9/9 days). Follow-up to closed #2090/#2083: the secret-name shape was fixed, but the runtime value is now rejected server-side and the workflow treats curl+echo as success. 2,438 runs.

**5 — `social-prediction-tracker` does real work but most scraper legs are dead (GREEN_VERIFIED_WITH_WARNINGS).** Run 49390842515 (2026-12-14 20:56Z, cron `55 */2 * * *`): StockTwits `168 predictions from 300 messages`, 4chan /biz/ 8, CoinCodex 3, Polymarket 2, YouTube KOL transcript 2; `Audit push complete: 11 recorded, 123 skipped from 7 platforms`, `Validated 134: 0 closed, 134 active`; `No changes to commit` because the outputs did not change. Warnings: all Reddit subreddits return HTTP 403 (`✗ All methods failed`), TradingView 0 ideas, CoinMarketCap 0 trending, Crypto Community 0, Substack 0 posts, 4chan 10→8, and Scrapling raises `Unknown parser argument: "auto_match"` on Kalshi/Limitless/CoinCodex/Web KOL/Crypto Community. 2,455 runs.

**6 — `sidecar-status-update` works as designed.** 49382533443 (2026-12-14 20:15Z, cron `5 */4 * * *`): fetches dashboard_data.json, prints `Wrote .../docs/SIDECAR_STATUS.md (7 sidecar entries)`, commits `chore(sidecar): refresh SIDECAR_STATUS.md 2026-12-14 20:15 UTC [skip ci]` (1 file changed), hub-vintage-guard and source-reversion-guard OK, `Pushed successfully on attempt 1`. 1,234 runs.

**7 — `sleeve-daily` works as designed.** 49172063049 (2026-12-13 22:23Z, cron `17 22 * * *`): marks 4 sleeves `as of 2026-12-13` — core-beta n=22 eq=$1,367.94 ret=-2.29%, etf-rotation eq=$393.54, etf-rotation-random eq=$395.22, etf-hold eq=$398.46 — writes the three JSON files (3 files changed, 44 insertions, 28 deletions), `Pushed successfully on attempt 1`. 31 runs. Negative returns are marks, not failure.

**8 — `specialized-scanners` works as designed.** 49349688542 (2026-12-14 17:35Z, cron `32 1,5,9,13,17,21 * * *`): saves 5 rocket picks (4281 B), short-dominant picks (7365 B) and 5 TSMOM picks (6146 B; BTC regime BEARISH, 20 symbols), commits `data: specialized scanner picks update [2026-12-14_17:39] [skip ci]`, `Pushed successfully on attempt 1`. 1,235 runs.

## Per-slug verdict summary

- **self_optimizing_trading** (49383468872, schedule): SILENT_FAILURE — cron `13 */4 * * *`, 1,179 runs total; issue #2321.
- **sidecar-status-update** (49382533443, schedule): GREEN_VERIFIED — cron `5 */4 * * *`, 1,234 runs total.
- **simulation-picks-resolver** (49040777010, schedule): SILENT_FAILURE — cron `29 23 * * 6`, 33 runs total; issue #2322.
- **sleeve-daily** (49172063049, schedule): GREEN_VERIFIED — cron `17 22 * * *`, 31 runs total.
- **social-prediction-tracker** (49390842515, schedule): GREEN_VERIFIED_WITH_WARNINGS — cron `55 */2 * * *`, 2,455 runs total.
- **social_investigation** (49288254873, schedule): SILENT_FAILURE — cron `24 12 * * *`, 211 runs total; issue #2323.
- **specialized-scanners** (49349688542, schedule): GREEN_VERIFIED — cron `32 1,5,9,13,17,21 * * *`, 1,235 runs total.
- **spike-scanner** (49385747415, schedule): SILENT_FAILURE — cron `26 */2 * * *`, 2,438 runs total; issue #2324.

## Issues filed this tick

- **#2321** — [self_optimizing_trading] green 4-hourly for 1,179 runs while it places 0 trades — CoinGecko fails on every symbol and equity is frozen at $10,000.00.
- **#2322** — [simulation-picks-resolver] green weekly while it resolves 0 picks — every OPEN pick is a Binance-style symbol yfinance cannot quote; bare except hides it.
- **#2323** — [social_investigation] green daily for 211 runs while it collects nothing — 2 hardcoded example traders and an unexpanded $(date).
- **#2324** — [spike-scanner] green every 2h for 2,438 runs while both trigger calls return Unauthorized, masked by || true.

## Not done

- No code PRs opened this tick; no merge-queue items (open PRs remain dependabot #2284 pandas and #2278 upload-artifact, untouched).
- `data/*.json` (generator-owned), `meta.json`, and the sheet untouched — verdicts live in the review files.
- Did not dispatch the disabled or stale workflows (owner decision); did not touch the deleted branch's history.
- Did not re-open or re-scan leaked-key work (#2081/#2077/#2074 stay closed). No literal key value is reproduced in any file from this batch.
- Did not commit `_state/t181_*` or the t191 scratch state files.
