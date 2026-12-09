# Review stub — forward-tracking-v2.yml (SUSPECT)

- **Repo / path:** `.github/workflows/forward-tracking-v2.yml`
- **Prompt signature:** schedule Q2, 194 runs, 494 min, `404:48`
- **Trigger (YAML):** schedule `28 * * * *` (hourly) + `workflow_dispatch`
- **Concurrency:** group `${{ github.workflow }}-${{ github.ref }}`, `cancel-in-progress: false`
- **Timeout:** 30 min (job `track-signals`)
- **Cache:** none
- **continue-on-error:** 0 explicit; shell `|| echo "Warning: failed to import ..."` on mutation/predictions imports (Import step)

## Latest-run evidence (main only)
| Run ID | Event | Conclusion | Created (UTC) |
|---|---|---|---|
| 48273030705 | schedule | success | 2026-12-09T09:39:43Z |
| 48263011247 | schedule | success | 2026-12-09T08:40:02Z |
| 48253837873 | schedule | success | 2026-12-09T07:39:26Z |

Note (ignored per brief): 48265980723 push `failure` on `fix/ml-retrain-requirements-pin` = known 0-job conflict-marker phantom.

Latest failing main schedule run: **47499437386** (2026-12-05T08:30:20Z), job `track-signals` (145609904184) `failure` at step 2 `Checkout repository`; steps 3–9 `skipped`. Same 2026-12-05 checkout incident as signal-recorder.

Quoted errors (`forward-tracking-v2_47499437386.log`):
```
##[error]fatal: could not read Username for 'https://github.com': terminal prompts disabled
The process '/usr/bin/git' failed with exit code 128
```

Green run 48273030705 masked errors (the `404:48` signature — job still succeeds):
```
yfinance - ERROR - HTTP Error 404: {"quoteSummary":{"result":null,"error":{"code":"Not Found","description":"Quote not found for symbol: KC=FUSDT"}}}
yfinance - ERROR - HTTP Error 404: {... "Quote not found for symbol: HE=FUSDT"...}
```
Count in this run: `HTTP Error 404` ×4 (`HE=FUSDT` ×2, `KC=FUSDT` ×2) across Import + Check resolutions steps.

## Root cause / status
**RECOVERED for job failure; ACTIVE silent data gap.** Dec-05 red = transient checkout auth (above), green since. The recurring 404s are not workflow failures: crypto-style `USDT` suffix appended to Yahoo futures tickers (`KC=FUSDT`, `HE=FUSDT`) → yfinance quote-not-found, script continues, those signals never get priced/resolved. Corpus `404:48` counts these in-log errors across green runs.

## Disposition + draft fix
- **Disposition:** SUSPECT → CLOSED-WATCH for the 404 signature; checkout incident closed (see signal-recorder).
- **Draft fix (in `forward_trade_executor_v2.py`, not YAML):** normalize symbol before yfinance — strip trailing `USDT` when base ends in `=F` (or map `KC=FUSDT→KC=F`, `HE=FUSDT→HE=F`), validate/skip unknown symbols once with a counter summary instead of per-run ERROR spam.
