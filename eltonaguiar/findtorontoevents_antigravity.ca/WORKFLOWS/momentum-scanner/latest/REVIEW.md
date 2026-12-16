# momentum-scanner — RED

- **Review:** 2026-12-16 04:15Z (automated fleet review, Hermes cron)
- **Run:** 49687342348 — failure — schedule on main — 2026-12-16T00:51:25Z
- **URL:** https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49687342348
- **Verdict:** RED — Binance klines HTTP 451 geo-block on the GitHub-hosted runner for all 24 symbols

**Cited log line (verbatim):**
```
WARNING: BTCUSDT: 451 Client Error:  for url: https://api.binance.com/api/v3/klines?symbol=BTCUSDT&interval=1h&limit=300
##[error]Process completed with exit code 1.
```

**Next run must show:** a run that fetches klines from a non-451 source (or falls back) and exits 0
