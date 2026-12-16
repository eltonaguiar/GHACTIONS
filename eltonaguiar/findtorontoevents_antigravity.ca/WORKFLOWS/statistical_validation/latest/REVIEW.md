# statistical_validation — RED

- **Review:** 2026-12-16 04:15Z (automated fleet review, Hermes cron)
- **Run:** 49686038303 — failure — schedule on main — 2026-12-16T00:43:12Z
- **URL:** https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49686038303
- **Verdict:** RED — genuine negative validation (Sharpe -2.714, PSR 0.000 on 2252 closed trades) — not a CI defect

**Cited log line (verbatim):**
```
##[error]returns failed statistical validation (1/4 checks)
```

**Next run must show:** either a PASS (after the strategy improves) or a documented decision; the Commit results step must stop being skipped on failure
