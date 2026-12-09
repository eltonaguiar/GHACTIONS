# Adjudication: dna-mutation-cycle
**Verdict: RED** · Run **48235246880** (schedule, 2026-12-09T05:20Z, concluded `failure`), log read.
    File "alpha_engine/dna_mutation_engine.py", line 106, in <genexpr>
      wins = sum(1 for t in trades if t.get("status") == "WON" or t.get("pnl_pct", 0) > 0)
    TypeError: '>' not supported between instances of 'NoneType' and 'int'
    ##[error]Process completed with exit code 1.
## Root cause
`t.get("pnl_pct", 0)` returns `None` - not 0 - when the key exists with an explicit null. The default only applies to a
missing key. Any closed pick with `pnl_pct: null` therefore kills the whole mutation cycle.
## Fix
    wins = sum(1 for t in trades if t.get("status") == "WON" or (t.get("pnl_pct") or 0) > 0)
and the same `or 0` guard at every other `pnl_pct` comparison in this file.