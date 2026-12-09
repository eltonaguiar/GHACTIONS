# Review Stub — enhanced-ml-crypto.yml (CONDITION)

**Workflow:** `enhanced-ml-crypto.yml` — "Enhanced ML Crypto Train & Predict"
**Repo:** eltonaguiar/findtorontoevents_antigravity.ca
**Review date:** 2026-12-09
**Severity class:** CONDITION
**Flagged signature:** `401:15` (of ~139 window runs)
**Classification:** RECOVERED

## Evidence

- **Recent runs (schedule):** last 3 schedule runs all `success` (48263545004, 48247348338, 48230793027; latest 2026-12-09T08:43Z).
- **Failing schedule runs in last ~400:** 17, all clustered on 2026-12-05 (47520860716, 47510539579, 47500291995, 47490378030, ...) — pre-fix.

## Log signature (run 47520860716, job `enhanced-ml`)

```
[external] SPX/VIX fetch failed: No module named 'yfinance'
[WARN] Binance funding rates failed (451 Client Error: ... premiumIndex), trying OKX...
[WARN] Binance geo-blocked, using OKX fallback for SOLUSDT
```

Root cause: **`yfinance` missing** at install time → SPX/VIX external-feature fetch failed → "trained 0 models — failing critical train path" exit 1. The `401` label matches external API auth/geo responses (Binance `451`/401-class, not a core workflow failure).

## YAML configuration

- **Triggers:** schedule `38 2 * * *` (daily retrain) + `38 */2 * * *` (predict); `workflow_dispatch` (mode input).
- **Concurrency:** group `enhanced-ml-crypto`, `cancel-in-progress: false`.
- **Permissions:** `contents: write` (job-level).
- **Job timeout:** `timeout-minutes: 90`.
- **Deps:** `pip install requests pandas numpy scikit-learn xgboost lightgbm joblib scipy pyarrow pytz yfinance` — **`yfinance` present** (fix already merged; YAML comment documents run 47520860716).
- **Failure notify:** `Notify ML channel on failure` step with `if: failure()`.

## Assessment

- **Signature real?** Yes, historically — an install-time `yfinance` gap caused a real train-path failure on 2026-12-05. **Already fixed** in YAML (yfinance in `pip install`). Current runs green.
- **Current state:** green; 0 failures in recent window.
- **Disposition:** keep. No action required; verify the fix is deployed to `main`.
