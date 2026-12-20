# deploy-vetted-picks — SILENT_FAILURE (held after newest run)

**Review:** 2026-12-19 19:28 EST (re-evidence of the newest main run)
**Verdict:** SILENT_FAILURE — held, not promoted. Newest main schedule run 50537954039 (2026-12-19T20:48:30Z) concluded `success` while emitting a zero-result pipeline and a missing artefact:

```
2026-12-19T23:48:59.3624603Z Vetted: 0, Rejected: 56
2026-12-19T23:48:59.3624740Z WARNING:__main__:No picks passed vetting!
2026-12-19T23:48:59.4585452Z ##[warning]artifact signal_aggregator/data/master_picks_history.json missing - nothing to stage
```

**Mechanism:** every one of the 56 candidates is rejected by the vetting gate on four fixed predicates (`Quality too low: 0.0`, `Low consensus: only 1 system(s)`, `Low confidence`, `No forward test data`), so the deploy step has nothing to stage and the run still reports green. That is exactly the masked-zero shape the verdict names — a green badge over an empty side effect.
**Next run must show:** `Vetted: N, Rejected: M` with N > 0 and `master_picks_history.json` present/staged (or an explicit, non-masked reason why zero is correct). Until then the newest green run is not evidence of a working deploy.
