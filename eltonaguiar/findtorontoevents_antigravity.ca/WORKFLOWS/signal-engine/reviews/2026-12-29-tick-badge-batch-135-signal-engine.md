# Badge batch 135 - signal-engine

- **Verdict:** GREEN_VERIFIED
- **Run:** [52656591757](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52656591757) (latest completed, conclusion success)
- **Reviewed:** 2026-12-30T02:25:00Z by hermes-deepseek-flash
- **Method:** run id resolved from this workflow's OWN runs endpoint (`/actions/workflows/signal-engine.yml/runs?branch=main`); log read from the run-zip endpoint (`/actions/runs/52656591757/logs`) and checked against the step conclusions of `/actions/runs/52656591757/jobs`.

## Mechanism

Scan mode ran against live data: 250 bars per symbol via the surviving binance data-api mirror (several binance/bybit sources are geo-blocked and skipped), 0 new picks, 3 active, then the data commit was rebased and pushed. Caveat: the audit-trail push moved 0/3 picks and that step is `|| echo` non-fatal by design - disclosed, but it means the audit trail gets nothing from this run.

## Cited runtime evidence (verbatim)

```log
2026-12-30T01:44:09.2073264Z 2026-12-30 01:44:09,206 [INFO] Scan complete: 0 new picks, 3 total active
2026-12-30T01:44:10.9327744Z 2026-12-30 01:44:10,932 [INFO] SignalEngine: 0/3 picks pushed to audit trail
2026-12-30T01:44:18.1655125Z Pushed successfully on attempt 1
```

## What the next run must show

`Scan complete: N new picks` (or 0 with the filters named) plus a successful push, and the 0/3 audit push either explained (no new picks to push) or fixed - it must not stay a silent `|| echo`.
