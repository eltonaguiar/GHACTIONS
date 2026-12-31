# Badge batch 4 - research-orchestrator - 2026-12-31

- **Verdict:** SILENT_FAILURE
- **Run:** 51910054853 (newest on main; conclusion success, created 2026-12-26T06:35:45Z)
- **Reviewed:** 2026-12-31 by hermes-deepseek-flash
- **Method:** run id from `gh run list --workflow research-orchestrator.yml --branch main`; log read with `gh run view 51910054853 --log`; quoted lines asserted verbatim as substrings of that log.

## Cited runtime evidence (verbatim)

```log
[swarm-run] all engines skipped; nothing to run.
[swarm-run] skipped 3 engine(s) due to missing keys: ['cerebras', 'deepseek', 'xai']
##[warning]P1 failed for futures
P1: loaded 20 citations from research_etf_p1_20260511T191546Z (engines: cerebras, deepseek, xai)
```

## Mechanism

Every LLM engine is skipped for missing API keys, P1 fails per asset class (warned, not fatal), and the pipeline re-synthesizes from cached May-2026 phase outputs (research_*_p1_20260511...) instead of new research. It still commits 113 files and uploads an artifact, so the weekly run is green while producing no new research; several P1 verify lines also report most cited URLs unreachable (e.g. 6/20 reachable, 14 hallucinated).

## Next run must show

At least one engine actually running (keys wired) or the run failing when all engines are skipped; P1 must not be downgraded to a warning; a fresh P1 timestamp, not 20260511.
