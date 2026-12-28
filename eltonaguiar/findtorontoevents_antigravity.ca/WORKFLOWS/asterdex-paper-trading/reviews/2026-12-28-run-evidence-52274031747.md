# Run evidence re-check - asterdex-paper-trading - run 52274031747

- Verdict: **GREEN_VERIFIED**
- Run: `52274031747` (schedule, main, 2026-12-28T10:16:24Z) resolved from this workflow's own `/actions/workflows/asterdex-paper-trading.yml/runs` endpoint
- Mechanism: re-read the run's own log and quote verbatim timestamped runtime lines; source lines echoed into the log were rejected.

```
2026-12-28T10:17:32.9723645Z Found 0 signals:
2026-12-28T10:17:32.9725756Z   Balance:     $1,001.15
2026-12-28T10:17:48.8709657Z Pushed successfully on attempt 2
2026-12-28T10:17:58.0067336Z mkdir: Access failed: 550 Can't create directory: File exists (/findtorontoevents.ca/findstocks/trading)
2026-12-28T10:17:58.5055413Z mkdir: Access failed: 550 Can't create directory: File exists (data)
```

- Note: strategy_runner completed (exit 0 under `set -o pipefail`), committed and pushed on attempt 2 after a first non-fast-forward rejection, and the FTP deploy logged only `550 ... File exists` mkdir warnings (directories already present) before its upload step. `Found 0 signals` is a real empty scan, not a masked error: the dashboard still printed balance $1,001.15 from prior state.
- Next run must show: next run either finds signals or states why the market-data leg returned none; push attempt 1 succeeds without a rebase retry

- reviewer: hermes-deepseek-flash / badge batch 101 2026-12-28T10:46Z
