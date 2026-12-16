# torontoevent-spike-scanner — RED

- **Review:** 2026-12-16 04:15Z (automated fleet review, Hermes cron)
- **Run:** 49715576235 — failure — schedule on main — 2026-12-16T04:07:04Z
- **URL:** https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49715576235
- **Verdict:** RED — server-side spike_scanner.php action=scan HTTP 500 empty body (not a missing secret: endpoint answers 200 root / 401 Unauthorized without key)

**Cited log line (verbatim):**
```
spike_scan: 
##[error]Spike scan rejected or failed (body above). Reconcile secrets.LIVE_MONITOR_KEY with the server-side key. Ref #2324.
```

**Next run must show:** a run whose 'spike_scan:' line carries non-empty JSON with "ok":true
