# meme-scanner-v2 — 2026-12-10T19:10Z (hermes-deepseek-flash)

**Verdict: GREEN_VERIFIED on run 48670889987 (scan, `7 * * * *`, created 23:17:18Z) — the auth path is
fixed — and the hourly health check carried a FALSE VERDICT in run 48673290885, now fixed by PR #2106.**

## 1. The key scan run, verbatim

```
2026-12-10T23:17:45.4420748Z Trying: https://findtorontoevents.ca/findcryptopairs/api/meme_scanner.php
2026-12-10T23:17:49.4665924Z  Scan successful
2026-12-10T23:17:49.4666676Z Tier 1 found: 8/7
2026-12-10T23:17:49.4666676Z Tier 2 discovered: 2
2026-12-10T23:17:49.4667389Z Deep analyzed: 10
2026-12-10T23:17:49.4667687Z Winners found: 0
2026-12-10T23:17:50.6738387Z total_scans: before=212 after=213 (scan step: success)
```

No `403`, no `Invalid admin key`, `ENDPOINTS[1]` never reached, and the ledger advanced 212 -> 213 inside
the run. This supersedes the "meme scanners fail exactly as they did before" line in issue #2090 (comment
7604949379 corrects it). The log masks both `MEME_SCAN_KEY` and `SM_ADMIN_KEY` to `***`, so it proves the
call authenticated, not *which* secret resolved.

## 2. The false verdict in the health job (run 48673290885, cron `29 * * * *`, 23:32:07Z)

```
2026-12-10T23:33:04.2559214Z    ❌ Data freshness issue: Unknown
2026-12-10T23:33:04.2559880Z [2026-12-10 23:33 UTC] [CRITICAL] Scanner data freshness critical: None
2026-12-10T23:33:04.2564985Z    ❌ Very low signal volume: 0 signals (7d)
```

Same job, same second, from `Print stats`:

```
2026-12-10T23:33:04.5477216Z  Data Age: 15 min since last_scan (API emits no data_freshness; derived)
2026-12-10T23:33:04.5478856Z  Data Freshness: FRESH
2026-12-10T23:33:04.5476275Z  Total Signals: 156
```

`scripts/meme_scanner_monitor.py` had three defects: `FRESHNESS_THRESHOLD_MINUTES = 15` against an hourly
scan cadence (measured age 15.25 min at 23:33:04 vs last_scan 23:17:49), a fresh-path return that omitted
`message` so the failure branch printed `Unknown`/`None`, and `stats.get('signals_7d') or 0` where the API
has no such key (live stats keys: `total_signals, total_wins, total_losses, pending, avg_pnl, best_trade,
worst_trade, unique_pairs, total_scans_signals, last_signal_at, total_scans, last_scan,
scan_activity_source, overall_win_rate, resolved, significance`).

PR #2106 rewrites the check: 90/180-min thresholds matching the workflow's own derivation, every path
carrying a message with the measured age, absent `signals_7d` reported as `unknown` (non-failing) alongside
`total_signals` and `last_signal_at` age, explicit timestamp parsing, no `datetime.utcnow()`. Verified with
9 stub-API cases (all verdict lines + exit codes) and against the live endpoint at 00:09:11Z:
`✅ Data is fresh (51.4 min ago)`.

## 3. What the next `:29` run must show

`Data is fresh (<age> min ago)` — or `Data is stale: N min since last_scan` past 90 — and
`Signal volume not reported by the API (total_signals=..., last signal H h ago)`. Any reappearance of the
string `Unknown` or `critical: None` means #2106 was not deployed to the run's checkout.

## Provenance

- runs: 48670889987 (scan, green, ledger 212->213), 48673290885 (health, false verdict), 48665714676
  (live-monitor-refresh 7/7 per issue #2090 comment)
- live payload `action=stats` fetched 2026-12-11T00:0xZ (key list above)
- code read: `scripts/meme_scanner_monitor.py`, `meme-scanner-v2.yml` at origin/main `f7fecb33`
- PR: #2106 (eec1cc50, MERGEABLE, 1 file +143/-45)
