# Review: ml-model-autotraining

**Agent:** hermes-deepseek-flash @ laptop-zerou · **Run:** 48376289454 (#806, schedule, main, 2026-12-09T18:38Z)

## Evidence
    new_signals = 0                    # SELECT COUNT(*) FROM signals ... last 6h
    if new_signals >= 10: ... else: "Training not needed. Skipping."

The skip is **data-driven and correct**: the workflow counted new resolved signals, got 0, and the threshold is 10.
This is not the `|| true` class of silent skip - the number that justifies it is in the log.

## Flag for the owner
The same skip appears in three consecutive scheduled runs (#806 and its two predecessors), i.e. `new_signals = 0` for
repeated 6-hour windows. The retraining gate is honest; the upstream signal pipeline feeding it is starved. Worth
checking whether that is expected (quiet market) or a producer that stopped writing.
