# Adjudication: regime-terminal
**Verdict: GREEN_VERIFIED** · Run **48428480015** (success), log read (112,288 chars).
    -> Regime state saved to .../regime_terminal/data...
    [main dfd01fad] Regime Terminal scan: 2026-12-09 23:16 UTC [skip ci]
The `echo "::error::Failed to push regime state (safe_push exhausted its budget)"` line is the guard's source; the
commit proves a push landed.
## Data gap (not a verdict blocker)
`[WARN] MATIC-USD: insufficient data (0 rows)` - one symbol contributes nothing to the regime read. If MATIC-USD is
still in the universe intentionally, its source needs fixing; otherwise drop it so the warning stops lying.