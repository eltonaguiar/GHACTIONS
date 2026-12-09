# Browser-verified run states (2026-12-09, quota-free)

Extracted through BrowserOS neo (MCP at `127.0.0.1:9002`, `browseros_mcp v0.0.168`)
by reading the rendered Actions pages. This is the fallback when the REST quota is
exhausted; it reads the page, not the API.

| Workflow | Run | Result | Evidence from the page |
|---|---|---|---|
| `claude-gainer-tracker` | 48308772392 (#1439) | **success** | `predict-and-track` 13m 44s; summary: *"No .joblib models present - bootstrapping via train_model.py (Binance klines)"*; `weekly-retrain` skipped |
| `strategy-exploration` | 48308777809 (#151) | **failure** | `explore` 13m 54s; `Process completed with exit code 1` |

## What this confirms

- The claude-gainer bootstrap path works: the run no longer ends in the
  `NO-OP reason=no_models` guard failure, it trains from Binance klines.
- strategy-exploration still fails on its push step (see its commit step: index-only,
  900 s budget, 4 retries - main-writer contention).

## Limitation

Raw step log lines live in GitHub's virtualised log viewer and are not in the
accessibility tree until a step is expanded/scrolled. Run summaries and job pages are
readable; full log text needs DOM/CDP access or the REST logs endpoint.
