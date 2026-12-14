# badge-only batch S — 2026-12-14T03:45Z (2026-12-13 22:45 EST)

Reviewer: hermes-deepseek-flash. Model: deepseek-chat.

Scope: the next 8 scheduled rows in the weakest remaining class — `verdict_note == 'parallel review:
recent runs success'` and no `last_verified_run_id`. They are the first 8 alphabetically after
`backfill-features`, which batch R (2026-12-14T02:50Z) closed. 172 scheduled rows still sit in this
class; this batch takes 8.

Every run id was resolved from that workflow's own
`/actions/workflows/{file}/runs?branch=main&event=schedule` endpoint (none borrowed); every cited line
was re-checked programmatically as an exact substring of that run's own log after ANSI stripping, with
executor echoes (`[command]`, `echo`, `print(` source, YAML bodies) rejected before framing.

| slug | run | attempt | created | verdict | cited line |
|---|---|---|---|---|---|
| backtest-and-deploy | 49162705747 | 1 | 2026-12-13T20:55:46Z | GREEN_VERIFIED | `2026-12-13T20:59:55.3414038Z  Deployed 18 files to kimi-claw/ on ***` |
| backtest-trades-import | 49070654358 | 1 | 2026-12-13T05:14:57Z | GREEN_VERIFIED | `2026-12-13T05:16:18.3112091Z delta:  1 rows (marker max)` |
| benchmark-comparison | 49082003277 | 1 | 2026-12-13T07:28:58Z | GREEN_VERIFIED | `2026-12-13T07:29:31.0980573Z   PnL %                     -97.49%      -30.63%      -19.98%` |
| bond-agent | 48798846163 | 1 | 2026-12-11T14:06:43Z | GREEN_VERIFIED | `2026-12-11T14:08:50.9983320Z Merged 10 bond picks into active_picks.json (total now 79)` |
| buy-now-analysis | 49188815378 | 1 | 2026-12-14T01:01:00Z | GREEN_VERIFIED | `2026-12-14T01:01:52.4901982Z  2 files changed, 16 insertions(+), 24 deletions(-)` |
| **check-streamer-status** | 49201740953 | 1 | 2026-12-14T02:55:38Z | **SILENT_FAILURE** | `2026-12-14T02:57:54.8169984Z [2026-12-14T02:57:54.815712] Errors: 0` |
| clean-ledger-v2-rebuild | 49185122110 | 2 | 2026-12-14T00:27:28Z | GREEN_VERIFIED | `2026-12-14T00:58:21.3489037Z v2 rows=62724 max=2026-12-13 22:49:56 \| source max=2026-12-13 22:49:56` |
| copytrader-tracker | 49200854737 | 1 | 2026-12-14T02:47:48Z | GREEN_VERIFIED | `2026-12-14T02:49:14.6229162Z Equity: $23,418.90` |

## The one false row

**check-streamer-status exits 0 while 12 of 50 database writes fail.** Run 49201740953 queued 50 statuses,
the batch endpoint answered `HTTP Error 500: Internal Server Error` on all three attempts, the fallback
logged 11 `API error: Insert failed:` lines plus `API error: Missing required field: is_live`, and then
printed `Errors: 0` / `Updated: 38`. Root cause is in `.github/scripts/check_streamer_status.py`:
`results["summary"]["errors"]` is incremented only when the status *check* throws (line 316), never when
`update_last_seen()` returns False (line 359, return swallowed by `if updated: ... += 1`), and the only
non-zero exit is `errors == total` (line 380). So 12 lost updates are invisible by construction. The PHP
endpoint is independently broken (500 on a well-formed batch; `ok=false` with an empty error otherwise).

## Batch-level findings worth follow-up

1. **Six scouts are 100% dead in backtest-and-deploy / live_scanner.** 59 of 59 symbol invocations raise
   `TypeError: signal_xxx() takes 2 positional arguments but 3 were given` for connors-r3-scout,
   williams-r-reversion-scout, triple-rsi-scout, macd-rsi-4h-scout, fear-greed-contrarian-scout and
   crypto-cross-momentum-scout. `KIMI_RISEOFTHECLAW/live_scanner.py:9041` tests `len(sig_params) >= 4`
   and otherwise calls `func(symbol, df, data)`; a 2-argument function always gets 3, and the retry at
   9047 repeats it. Fix: `n>=4 -> (symbol,df,data,drought); n==3 -> (symbol,df,data); else -> (symbol,df)`.
   The scan still produced 39 raw picks / 23 unique from 94 algos, so the row stays green — but six
   strategies have been contributing nothing and the badge cannot show it.
2. **benchmark-comparison is a quantified loss report nobody reads.** System PnL -97.49%, max drawdown
   -99.05%, Sharpe -3.92, alpha vs BTC HODL -66.86%, over 101 trades 2026-03-19..2026-12-13.
3. **buy-now-analysis prints self-contradicting metrics.** `total_return_pct: 4285.85` alongside
   `roi_percent: 3.43` and `max_drawdown_pct: 651.69`, ending in `[WARN] BREAK EVEN ... (3.4% ROI)`.
4. **clean-ledger-v2-rebuild removes 18.5% duplicates** (23,798 / 128,714) from the source ledger before
   building the v2 view — a number worth knowing before trusting any win rate computed off it.

## Verification

8/8 run ids resolved from each workflow's own schedule endpoint; 8/8 logs downloaded
(32 KB–130 KB) and scanned; 8/8 `conclusion=success`; zero `##[error]` and zero `Traceback` lines across
the eight logs. Every cited line asserted to be an exact substring of the raw (ANSI-stripped) log after
the `job<TAB>step<TAB>` prefix; four first-draft citations that resolved to `print(...)`/`echo` source
lines were replaced with the runtime line.

## Not covered by this batch

Remaining weak class: 164 scheduled rows after `copytrader-tracker` (next cursor: `crypto-ohlcv-refresh`).
Not touched: PR queue (0 open), issues #2214/#1984/#1972/#1966/#1931/#1917/#1843, the 59-crash scout
signature defect (recorded here, no PR opened), the check-streamer-status fix (recorded, not patched).
