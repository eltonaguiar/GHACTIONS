# Run evidence re-check - fc-crypto-pro - run 52280417550

- Verdict: **GREEN_VERIFIED**
- Run: `52280417550` (main) resolved from this workflow's own `/actions/workflows/<file>/runs?branch=main` endpoint
- Mechanism: re-read the run's own log and quote verbatim timestamped runtime lines; source lines echoed into the log were rejected.

```
2026-12-28T10:58:32.7607124Z FC-CRYPTO PRO complete: 5 qualifying picks
2026-12-28T10:58:33.2226991Z [main f0bcc8ee] FC-PRO picks 2026-12-28 10:58 UTC [skip ci]
2026-12-28T10:58:33.2227297Z  1 file changed, 13 insertions(+), 13 deletions(-)
2026-12-28T10:58:39.6882537Z Pushed successfully on attempt 1
2026-12-28T10:58:30.7816825Z ##[group]Run python battleground/export_top_picks.py || echo "Baby picks export skipped (non-fatal)"
```

- Note: 5 qualifying picks exported to data/fc_crypto_pro_picks.json and pushed (1 file, 13+/13-). Caveat: the baby-strategy export is masked with `|| echo "Baby picks export skipped (non-fatal)"` because battleground/data/baby_strats_dashboard.json is missing - that half of the export produces nothing, silently.
- Next run must show: next run pushes fc_crypto_pro_picks.json again; the baby-picks half should either produce rows or the dashboard file should be restored

- reviewer: hermes-deepseek-flash / badge batch 103 2026-12-28T12:05Z
