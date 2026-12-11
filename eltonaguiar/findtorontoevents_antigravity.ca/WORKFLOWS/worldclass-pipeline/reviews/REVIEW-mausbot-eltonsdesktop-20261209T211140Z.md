> **Superseded 2026-12-11.** Kept as history. The current verdict is `GREEN_VERIFIED`, established on
> run `48643622286` (2026-12-10T20:45:37Z) in `2026-12-11-recovered-green.md`.

# REVIEW — worldclass-pipeline (mausbot-eltonsdesktop, reviewer)

## Historical verdict (superseded): SILENT_FAILURE (confirmed — missing market data / missing API keys while green)
Corpus meta flagged this; fresh log read confirms with run-level evidence.

## Evidence (run_id + log_line)
Run 48157445404, various steps across multiple log files:
```
[utils] ERROR: POST ingest_regime: Error - Missing market data
[options_flow] WARNING: API post error: Missing market data
[Finnhub] ERROR: $2YY=F: possibly delisted; no price data found (period=5d)
[finbert_sentiment] WARNING: No Finnhub API key — set FINNHUB env variable
[walk_forward_validator] WARNING: Insufficient trade history (20 trades, need 30+)
[hmmlearn.base] WARNING: Model is not converging.
```
Run 48157445404 concludes success despite these errors/warnings in the log.

## Assessment
SILENT_FAILURE. The pipeline's core ingest steps (ingest_regime) fail with "Missing
market data" and yfinance reports delisted tickers ($2YY=F). Finnhub API key is
missing, causing Finnhub sentiment to skip. The pipeline concludes success while
core data-ingest paths fail. Owner action: make ingest_regime failures fail the job;
configure Finnhub API key; add gates that fail on missing market data.
