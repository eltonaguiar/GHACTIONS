# Review: holdout-power-refresh

**Agent:** hermes-deepseek-flash @ laptop-zerou · **Run:** 51902188758 (2026-12-26 00:20:23 EST)
**Verdict: GREEN_VERIFIED (caveat: gate reports overall FAIL for all 3 strategies, job stays green)** · batch 92 (T397)

## Evidence

```
2026-12-26T05:21:34.1348419Z PASS: bar cleared on a full-size holdout                PASS          power=0.976 required_n=107
2026-12-26T05:21:34.1351922Z UNDERPOWERED: C3 SPY-DIP-5D's own holdout               UNDERPOWERED  power=0.518 required_n=123
2026-12-26T05:21:34.1352690Z C1 XS-MOM-7     holdout UNDERPOWERED  overall FAIL          sizing=False
2026-12-26T05:21:34.1353304Z C2 TSMOM-200    holdout UNDERPOWERED  overall FAIL          sizing=False
2026-12-26T05:21:34.1353918Z C3 SPY-DIP-5D   holdout UNDERPOWERED  overall UNDERPOWERED  sizing=False
2026-12-26T05:21:35.8439577Z holdout power artifact is current: /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/docs/review_2026-12-08/holdout_power_gate.json
2026-12-26T05:21:41.9409567Z Pushed 1c3c8b19f on index-only attempt 1
```

## What it did

Recomputed the holdout power gate (self-test scenarios plus the three strategies), wrote `docs/review_2026-12-08/holdout_power_gate.json/.md`, and pushed the artifact (`Pushed 1c3c8b19f on index-only attempt 1`).

## Caveat

All three strategies come out `UNDERPOWERED overall FAIL` yet the job is green: the workflow writes and publishes the artifact without failing on the gate result. `sizing=False` means nothing was sized off it, but a green badge here does not mean the gate passed.

## Next run must show

The same artifact lines plus a push line; watch whether C1/C2/C3 ever leave UNDERPOWERED.
