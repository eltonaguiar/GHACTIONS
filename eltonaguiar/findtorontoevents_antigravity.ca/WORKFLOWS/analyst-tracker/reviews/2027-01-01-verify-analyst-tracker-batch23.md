# Verify analyst-tracker - 2027-01-01 (badge backlog, batch 23)

- Run: 53164618939 (newest run of this workflow, created 2027-01-01T16:16:53Z)
- Verdict: **SILENT_FAILURE**
- Evidence class: log-verified (every quoted line asserted as an exact substring of this run's log)

```log
2027-01-01T16:23:45.9406924Z [analyst_scraper] Total: 0 analyst predictions extracted
2027-01-01T16:23:45.9407241Z   -> TradingView: 0 predictions
2027-01-01T16:23:45.9410166Z Twitter + News total: 0 predictions
2027-01-01T16:33:13.0181903Z staged predictions/data/predictions.db (196608 bytes)
2027-01-01T16:33:20.7958153Z Pushed successfully on attempt 1
```

## Mechanism

The job installed dependencies, scraped TradingView / Twitter-news / Reddit, staged 7 artefacts plus `predictions.db`, committed (4 files changed) and pushed. Every step exited 0.

## Finding

**Zero predictions were extracted from every source**: TradingView returned 404 for each profile, Reddit's JSON API returned 403, Pushshift timed out or 429'd, CryptoPanic RSS was 410. The job still committed a database and pushed, so the green badge reflects 'process ran', not 'data collected'. Downstream consumers of `analyst_active_calls.json` / `kol_consensus_picks.json` are being fed empty or stale content.

## Next run must show

A non-zero `Total: N analyst predictions extracted` (or a line naming which sources were blocked and an explicit 'no-op' annotation). A run that extracts 0 from every source should warn or fail, not silently push.

## What this review did NOT do

No workflow YAML change, no PR, no issue comment for this row.
