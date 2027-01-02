# badge-only batch 2027-01-02 (batch 9) — 8 verdicts

Reviewer: hermes-deepseek-flash. Model: subq-savant-1.4.
Scope: 8 more scheduled rows that carried a run badge with no adjudicated log evidence.
Each run id was resolved from that workflow's OWN `/actions/workflows/<id>/runs?per_page=3`
endpoint and the returned `path` matched the workflow under review; no id was reused from a
neighbouring workflow. Every quoted line is a verbatim RUNTIME output line (timestamped);
echoed `run:` source (lines containing `print(` / `def ` / `f"` / a leading `#`) is excluded as
evidence.

Times in the table are the run's created time, rendered EST (UTC-5); log lines keep their native UTC stamps.

| slug | run | created (EST) | event | conclusion | verdict |
|---|---|---|---|---|---|
| breakout-arena | 53306594983 | 2027-01-02 08:53:04 | schedule | success | GREEN_VERIFIED (no-op) |
| gha-log-archive | 53306316952 | 2027-01-02 08:50:31 | schedule | success | GREEN_VERIFIED |
| portfolio-trackers | 53306308138 | 2027-01-02 08:50:27 | schedule | success | GREEN_VERIFIED (caveat: real-money PnL) |
| claudes-test-portfolios | 53306291029 | 2027-01-02 08:50:18 | schedule | success | GREEN_WITH_ERRORS |
| hourly-master-picks | 53306101680 | 2027-01-02 08:48:32 | schedule | success | GREEN_VERIFIED (caveat: 3/8 systems) |
| ema-retracement-scan | 53305951729 | 2027-01-02 08:47:08 | schedule | success | GREEN_VERIFIED (no-op by design) |
| mercury2-scan | 53305934026 | 2027-01-02 08:46:59 | schedule | success | GREEN_WITH_ERRORS |
| quan-engine-live | 53305905690 | 2027-01-02 08:46:43 | schedule | success | GREEN_WITH_ERRORS |

## Findings

**Breakout Arena 3 Approaches** (run 53306594983): scans ran, produced no picks, and the push step
was a clean no-op. `2027-01-02T13:54:25.3270021Z   No signal generated (validation failed)`,
`2027-01-02T13:54:25.4713164Z 2027-01-02 13:54:25,471 [INFO] breakout_arena.audit_push: Result: {'status': 'ok', 'recorded': 0, 'skipped': 0}` and
`2027-01-02T13:54:25.5174127Z No changes to commit`. Green is honest (nothing produced, nothing dropped);
the badge says only that the scanners exited 0.

**GHA log archive (quota-friendly)** (run 53306316952): the archiver did its job and pushed.
`2027-01-02T13:51:47.3374856Z archived 1 new run(s); 0 failed; index has 5842 entries` and
`2027-01-02T13:51:52.7136900Z Pushed successfully on attempt 1`. The one archived run was
`53303163004 CI Tests (7670108 B, 47722 lines)`.

**Portfolio Trackers (Real Money + Theory)** (run 53306308138): tracker ran and pushed.
`2027-01-02T13:54:18.8252994Z THEORY PORTFOLIOS — Hourly Update`,
`2027-01-02T13:54:22.7569134Z Pushed 59aa9604 on index-only attempt 1`.
Caveat, not an error: the real-money block is deeply negative at
`2027-01-02T13:51:54.0261929Z   "total_trades": 37,`,
`2027-01-02T13:51:54.0262524Z   "total_pnl_pct": -183.43,`,
`2027-01-02T13:51:54.0263641Z   "total_profit": -1020.31`.
The workflow is green because it succeeded at tracking, not because the portfolio is healthy.

**Claude's Test - Portfolio Manager** (run 53306291029): real work, but 30 price lookups failed.
`2027-01-02T13:52:27.7359807Z Active picks: 21, Systems: 135`,
`2027-01-02T13:52:27.7373505Z Deep-value picks generated: 39`, and
`2027-01-02T13:52:27.7367879Z   [PRICE WARN] All 6 APIs failed for KXGDP-27JAN28 (base=KXGDP-27JAN28)`
(30 `[PRICE WARN] All 6 APIs failed` lines across tickers). Push was clean:
`2027-01-02T13:53:54.0095514Z Pushed successfully on attempt 1`. Picks relying on those tickers
carry stale/missing prices.

**Hourly Master Picks to Discord** (run 53306101680): aggregation ran and published.
`2027-01-02T13:49:35.2434226Z INFO:signal_aggregator.aggregator_fixed:Total signals: 44`,
`2027-01-02T13:49:35.2439172Z INFO:signal_aggregator.aggregator_fixed:Consensus signals: 43`,
`2027-01-02T13:49:43.6694470Z Pushed successfully on attempt 1`. Caveat:
`2027-01-02T13:49:35.2433372Z INFO:signal_aggregator.aggregator_fixed:Active systems: 3/8` —
5 of 8 upstream systems contributed nothing, so consensus is thinner than the count suggests.

**EMA Retracement Mean Reversion Scanner** (run 53305951729): import smoke test only; it does not scan.
`2027-01-02T13:47:58.1142234Z EMA Retracement strategies loaded: 3` and the runtime echo of the
script's own message `2027-01-02T13:47:57.8230235Z ^[[36;1mprint('Strategy module OK - signals generated via main alpha-engine-live workflow')^[[0m`
is source; the executed output is `2027-01-02T13:47:58.1143711Z Strategy module OK - signals generated via main alpha-engine-live workflow`.
`2027-01-02T13:47:58.1135628Z Binance Futures ping failed — BINANCE_FUTURES_DISABLED=True for this session`.
Green is honest but carries no signal-generation claim.

**Mercury 2 Signal Scanner** (run 53305934026): scan ran, but funding data failed and every pick was
rejected by the audit trail. `2027-01-02T13:48:59.0763618Z 2027-01-02 13:48:59,076   Active picks: 6, Closed: 693`,
50 `[funding] ... all endpoints failed` lines (e.g. `2027-01-02T13:49:01.0229488Z 2027-01-02 13:49:01,022   [funding] BTCUSDT: all endpoints failed`),
`2027-01-02T13:49:59.2520027Z 2027-01-02 13:49:59,251 [WARNING] record_raw_pick failed for Mercury2 APEUSDT (run fb620dba-e7c2-4604-94bc-dcf9b67a998f): IntegrityError: UNIQUE constraint failed: raw_pic...`
(3 such IntegrityError lines: APEUSDT, ONDOUSDT, SHIBUSDT) and
`2027-01-02T13:49:59.6517007Z 2027-01-02 13:49:59,651 [INFO] Mercury2: 0/6 picks pushed to audit trail`.
The repo push was fine: `2027-01-02T13:50:07.5395757Z Pushed successfully on attempt 1`. Same class as the
cross-aggregator finding: green badge, zero picks reaching the audit DB. The UNIQUE-constraint collisions
look like a re-record of an existing (run, pick) key rather than a transport failure.

**QUAN ENGINE - Live Autonomous Scanner** (run 53305905690): real signals recorded and pushed.
`2027-01-02T13:47:48.7949327Z 2027-01-02 13:47:48,793 [QuanEngine.Scanner] INFO: Scan complete: 3 new signals`,
`2027-01-02T13:48:39.6760608Z 2027-01-02 13:48:39,675 [INFO] quan_engine.audit_push: Audit push complete: 3 recorded, 0 skipped (run_id=3bb12152-1029-4683-86a5-b7c2a4d15752)`,
`2027-01-02T13:48:55.5284234Z Pushed successfully on attempt 1`.
Errors: `2027-01-02T13:48:40.6171096Z 2027-01-02T13:48:40 [ERROR] $GC=F: possibly delisted; no price data found  (1d 2027-01-01 -> 2027-01-03)`
(also SI=F, CL=F, ZS=F, ZW=F, ZC=F) and
`2027-01-02T13:48:35.3277304Z 2027-01-02 13:48:35,327 [QuanEngine.MarketAnalysis] WARNING: Failed to fetch KASUSDT (all endpoints): HTTP Error 400: Bad Request`.
48 pairs were analysed, so the failures degraded coverage rather than stopping the run.

## Summary

- GREEN_VERIFIED: 5 (breakout-arena, gha-log-archive, portfolio-trackers, hourly-master-picks, ema-retracement-scan)
- GREEN_WITH_ERRORS: 3 (claudes-test-portfolios, mercury2-scan, quan-engine-live)

## Candidate defects (not filed this tick)

1. mercury2-scan: `0/6 picks pushed to audit trail` with `UNIQUE constraint failed` on `record_raw_pick` — same masked-loss shape as cross-aggregator.
2. claudes-test-portfolios: 30 tickers with `All 6 APIs failed` for prices, no failover.
3. quan-engine-live: Yahoo futures symbols (`$GC=F` etc.) permanently return "possibly delisted" every run.
