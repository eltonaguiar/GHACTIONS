# badge-only T181 — futures-agent

- workflow file: `.github/workflows/futures-agent.yml` (id 282205681)
- run: 49175866271 (schedule), created 2026-12-13T22:59:40Z
- verdict: **GREEN_VERIFIED**

```
2026-12-13T23:00:25.6964702Z ##[warning]FUTURES emitter produced 0 QUALITY picks from 3 raw on healthy data (15/15 symbols loaded) — all raw picks rejected by curation gate (confidence>=0.50 AND risk_reward>=1.15 AND elite_score>=45); FUTURES pick volume is zero
```

15/15 futures symbols loaded; 3 raw picks, 0 quality picks — emitter's own annotate-don't-fail warning fires (curation gate confidence>=0.50 AND risk_reward>=1.15 AND elite_score>=45 rejects all 3). BINANCE_FUTURES_DISABLED=True for the session. Commit dfadccbc pushed attempt 1. 0/10 fails; zero-volume, not silent.
