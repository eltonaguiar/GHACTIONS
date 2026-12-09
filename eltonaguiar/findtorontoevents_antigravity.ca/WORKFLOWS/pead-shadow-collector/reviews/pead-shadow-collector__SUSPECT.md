# Review stub — pead-shadow-collector.yml

**Status:** SUSPECT — reviewed. **Verdict:** Recovered — 404/429 signals are benign upstream data/rate-limit events; fail-open design; current schedules green.

## Trigger / config
- Triggers: `schedule` weekdays 22:11 UTC, `workflow_dispatch`.
- Job `collect-pead-shadow`: `ubuntu-latest`, `timeout-minutes: 35`. Permissions `contents: write`. Concurrency `pead-shadow-collector`, cancel-in-progress false.
- Steps: install yfinance/pandas/numpy → refresh earnings calendar (Finnhub, TTL-cached, `|| warning` on failure) → run PEAD shadow runner (`|| warning`, fail-open) → commit shadow log + earnings cache (`safe_push.sh` 3× outer retry with 120s backoff).

## Signal
- ~6 runs, ~7.3 min avg. Flagged `404:16`.

## Evidence
- **Failing/warning pattern** (run 45769511054, 11/26): the earnings-calendar fetch emits hundreds of `HTTP Error 429: Too Many Requests` warnings from Finnhub free tier (per-ticker). These are WARNINGs under `|| echo "::warning::"`, not step failures. Commit step has outer retries for the nightly commit-storm.
- Recent schedules (12/02–12/08) all success.

## Root cause
- The `404:16` signal = Finnhub/earnings calendar 404s for tickers without fundamentals (same class as picks-now). The 429s are free-tier rate limits. Both are absorbed by the fail-open `|| warning` guards and the earnings-cache persistence (which ensures the S&P500 universe completes over 2–3 runs).

## Recovered?
- Yes. No action; the fail-open design already guards the data-provider flakiness.
