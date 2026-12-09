# backfill — GREEN_VERIFIED

**Run:** 48376340342 (2026-12-09T18:38:46Z, `schedule`, `main`, conclusion: success)

## Cited log

```
=== Backfill complete ===
TOTAL                                    187534885
Nothing to push — local HEAD matches origin/main
```

The per-source table above `TOTAL` has 27 rows and **sums to exactly 187,534,885**, so the total is internally
consistent with the column it sits under.

## What the numbers say

| source | rows | share |
|---|---|---|
| `coinglass` | 184,625,734 | **98.4%** |
| `alpha_engine` | 1,302,965 | 0.69% |
| `ml_battleground_system_f_clawsofdoom` | 638,594 | 0.34% |
| `battleground` | 613,589 | 0.33% |
| `kimi_riseoftheclaw` | 237,634 | 0.13% |
| 22 further sources | ≤48,553 each | 0.1% combined |

The backfill is one vendor's history (`coinglass`) plus a long tail: 22 of the 27 sources contribute under 0.1%
of the rows between them, down to `bundle_babies` at 4.

## Why this is green and honest

The work is a database write, not a commit — `Nothing to push — local HEAD matches origin/main` is the correct
outcome for a run that changes no file, and it says so rather than failing. The table plus a total that adds up
is a better audit trail than most rows in this corpus provide.

## Caveat

A total dominated 98.4% by one source will move for reasons unrelated to the other 26. If this number is ever
watched for regressions, watch a per-source series, not the total.
