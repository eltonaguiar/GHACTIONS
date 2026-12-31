# Badge batch 8 - insider-trades-refresh - 2026-12-31

- **Verdict:** GREEN_VERIFIED
- **Run:** 52291799091 (newest completed on main; conclusion success, schedule, created 2026-12-28T12:08:57Z)
- **Reviewed:** 2026-12-31 by hermes-deepseek-flash
- **Method:** run id resolved from this workflow's OWN runs endpoint (`gh api repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/workflows/insider-trades-refresh.yml/runs?branch=main`); log read with `gh run view 52291799091 --repo eltonaguiar/findtorontoevents_antigravity.ca --log`; every quoted line asserted verbatim as a substring of that log before writing.

## Cited runtime evidence (verbatim)

```log
2026-12-28T12:14:57.8994968Z 2026-12-28 12:14:57 [refresh_insider_trades] INFO: Done | tickers ok=119 fail=34 | rows upserted=1457 | open-market BUYS (P)=19
```

## Mechanism

The refresh finished with 119 tickers ok, 34 failed and 1,457 rows upserted (19 open-market buys). Every failure is the disclosed 'WARNING: <ticker>: no CIK' (ETFs without a company CIK), not an exception; no error markers appear in the log.

## Next run must show

A later run must again print its Done summary with rows upserted > 0 and no traceback.
