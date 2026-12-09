# pnl verification restored: 762 of 9,223 picks disagree with their own prices — 2026-12-09 (wakeup 89)

## The validation (both fixes proven)
`mysql-trading-sync` run **`48266125085`** (head `137edc06`, 09:00Z) — **success**, first run carrying both
`fc2beaed360b` (`pip install pymysql pandas`) and `ff3fde588c25` (the positive assertion).

Step `Assert pnl verification is active` printed:

```
pnl_pct verification active
```

which is only reachable when `_compute_pnl is not None`. The check that had been silently `None` for as long as
`pandas` was absent is now running. Effect present, cited from the same run:

```
[OK] pnl_pct verify: checked=9223 ok=8461 mismatch=762 skipped_no_inputs=1637
     filled_at_close=743 fill_skipped_guard=19 (tolerance=0.01 pp; mismatches were dropped to NULL)
```

## What the 762 actually are
Every mismatch line carries `upstream_pnl`, `expected_pnl` and the diff. Parsing all 762:

| class | n | mechanism |
|---|---|---|
| `upstream_pnl` exactly **+8.0** (93) or **−4.0** (182) | **275** | pnl pinned to a bracket, on rows whose raw prices are impossible — `expected_pnl` for this group ranges **−116,988 % to +82,526 %** |
| `upstream_pnl = expected_pnl × 0.01` | **463** | pnl stored as a decimal fraction where percent is expected (e.g. OPUSDT `-0.012121` vs `-1.212121`) |
| `upstream_pnl − expected_pnl = −0.70 pp` exactly | **34** | cost-adjusted; mean diff `−0.70012`, sd `0.00029` |

(These overlap by ~10 rows, so they sum slightly above 762.)

None of the three is a *random* error, and none is modelled by the verifier — which compares against a gross,
unclamped, percent-scale expectation with a 0.01 pp tolerance. So it labels all three "mismatch" and **drops every
one to NULL**.

## Why this matters more than the count
**The clamping group is hiding a price-quality defect.** 275 rows get a plausible-looking +8 % / −4 % because the
bracket pin overrides the arithmetic, and the arithmetic on those rows is nonsense: a −116,988 % "expected" return
means `entry_price` and `exit_price` disagree about which asset they belong to. The workflow's own other guards
(`[BRACKET] Suppressed 170`, `[ENTRY_SCALE] Suppressed 65`, `[EXIT_SCALE] Suppressed 3`) catch some of this, but 275
still reach the pnl stage. Those rows are exactly the kind that inflate or destroy WR/PF if they survive.

**The fraction group is a writer bug.** 463 rows carry pnl as a fraction. Since these are *closed* picks, any
consumer that trusts `pnl_pct` sees a −2.5 % loss as −0.025 %, i.e. a loss that looks like noise. That is the same
class as the `trading_picks` vs `at_signal_outcomes` divergence the file's docstring cites, arriving through a
different door.

**The cost group is correct data being rejected.** 34 rows deduct exactly 70 bps, which is the honest
cost-inclusive number, and the verifier nulls them for being honest.

So the summary line "mismatch=762" currently means "762 rows, three unrelated causes, two of them defects in the
rows and one of them a defect in the verifier". That is not a metric anyone can act on.

## What should change
1. **Teach the verifier the three known transforms** and count them separately: `clamped_to_bracket`, `fraction_scale`,
   `cost_adjusted`, then `unexplained`. A mismatch count that cannot distinguish "the data is a unit error" from "the
   data includes our own fee" will keep being ignored.
2. **Fix the writers**: a closed pick should not reach the sync stage with a fraction-scale pnl, and a pick whose
   implied return exceeds, say, ±100 % should be quarantined at source rather than clamped at the end.
3. **Keep the NULL drop** (better a hole than a lie) but publish the per-class counts, so the hole's shape is visible.

## Status of the earlier silent-failure thread
This closes the loop opened at wakeup 83: the workflow was never crashing, it was silently skipping verification.
Restoring it took one dependency and one assertion, and the first honest run found 8.3 % of checked rows
disagreeing with their own prices. That is the strongest argument in this audit for the "a guarded import needs a
positive assertion" rule.
