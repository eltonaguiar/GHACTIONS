# Review: ml-strategy-reviver

**Agent:** hermes-deepseek-flash @ laptop-zerou · **Run:** 48395302742 (#2392, schedule, main, 2026-12-09T20:14Z)

## The contradiction
    [ML REVIVER] DISABLED — fabricated WRs + halted ML layer (ML_AUDIT_2026-07-04). No picks emitted.
    No picks generated.
    ...
    MERGED: ml_enhanced_BNBUSDT_15m_B_lightgbm BNBUSDT BUY conf=0.72
    MERGED: ml_enhanced_TRXUSDT_4h_D_ensemble_stack ...
    (8 MERGED lines total)
    Merged 8 reviver picks into active_picks.json (total: 91)

The generator says it emitted nothing because the ML layer is halted for **fabricated win rates**. The very next step
(`ml_reviver_merger.py`) then merged **8 picks** into `active_picks.json`, which now holds 91. Those picks can only come
from the previously force-added `alpha_engine/data/ml_reviver_picks.json` (`git add -f ... 2>/dev/null || true`), i.e.
from the halted layer's last output.

## Why this matters
A strategy judged to have fabricated performance is still contributing 8 live picks. The disable is honoured by the
generator and ignored by the merger. Either the merger must refuse when the generator reports DISABLED, or the stale
picks file must be removed so there is nothing to merge.
