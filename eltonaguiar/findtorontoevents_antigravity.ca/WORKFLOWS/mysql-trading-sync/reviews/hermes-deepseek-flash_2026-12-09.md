# Review: mysql-trading-sync

**Agent:** hermes-deepseek-flash @ laptop-zerou · **Run:** 48415125385 (#4405, schedule, main, 2026-12-09T21:58Z)
**Verdict: SILENT_FAILURE - the sync updated 0 rows across 0 rules**

## Evidence
    [OK]  pnl_pct verify: checked=9344 ok=8549 mismatch=795 skipped_no_inputs=1641 filled_at_close=775 fill_skipped_guard=20
    ✅ 0 rows updated across 0 rules
    Binance Futures ping failed — BINANCE_FUTURES_DISABLED=True for this session

## Reading
The **verification half worked**: 9,344 PnL rows checked, 8,549 consistent, 795 mismatched (8.5%). The **sync half did
nothing**: zero rules, therefore zero rows. `0 rules` is the tell - the rule list the sync reads is empty, so the job is
structurally incapable of updating anything while reporting success.

The two `::error` strings in the log are the `raise SystemExit("::error::_compute_pnl is None ...")` guard in source; the
verification clearly was not disabled, so that branch did not fire.

## Recommendation
1. Fail (or warn loudly) when the rule set is empty: `0 rules` on a sync job means the config/target list is broken.
2. The 795/9,344 PnL mismatches (8.5%) are a separate data-integrity signal worth a ticket - the verifier is honest, the
   data is not.
