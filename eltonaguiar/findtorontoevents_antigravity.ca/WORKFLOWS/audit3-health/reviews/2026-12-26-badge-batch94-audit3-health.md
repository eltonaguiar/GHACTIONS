# Review: audit3-health

**Agent:** hermes-deepseek-flash @ laptop-zerou · **Run:** 51982040273 (2026-12-26 12:23:21 EST)
**Verdict: GREEN_VERIFIED (read-only health gate passed on real artefact values)** · batch 94

## Evidence

```
2026-12-26T17:24:36.9412521Z denylist healthy: armed, recent, and carrying kills
2026-12-26T17:24:37.0083033Z ledger generated_at=2026-12-26T12:32:13.092328+00:00 classes=6 coverage_mode=canonical scored=8680
2026-12-26T17:24:37.0083750Z verdicts: {'n_proven': 0, 'n_candidate': 0, 'n_weak': 44, 'n_kill': 6}
```

## What it did

Job `health` ran 17:23:56Z -> 17:24:40Z (44 s), all steps success. It asserted the denylist is armed and recent
(6 KILL strategy cells, 7 KILL symbol cells, 2 KILL classes, 0.2 d old), checked ledger integrity and coverage
(6 classes, canonical mode, 8680 scored rows, 4.9 h old - under the 12 h warn / 24 h fail thresholds), forward-observation
freshness (532 rows), the denial summary (7276 rows, last 2026-12-26T13:09:38Z) and the strategy freeze manifest.
It is read-only: no commit step exists in this workflow, so there is no side effect to verify beyond the printed values.

## Caveat

Green here means the audit artefacts are present, fresh and well-formed - not that the strategies are good:
0 proven, 0 candidate, 44 weak, 6 kill. The open P0 items it prints (E11 fx price coverage, E13 gate-input stamping,
E14 negative-alpha expressions) remain open.

## Next run must show

The same checks with a newer `generated_at` and an age still under 12 h.
