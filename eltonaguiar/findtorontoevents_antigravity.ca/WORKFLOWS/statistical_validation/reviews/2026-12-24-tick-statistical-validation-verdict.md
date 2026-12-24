# statistical_validation - RED VERIFIED (2026-12-24)

## Summary
Both rows RED: 4 scheduled runs straight (51475305554 12-24, 51210797917 12-23, 50937291076 12-22, 50560583311 12-20); 8 failure / 3 cancel / 19 success in last 30. Failing step 5 'Run Statistical Validation'.

## Root Cause
**alpha_engine/data/closed_picks.json on main holds 502 rows (475 rapid_fire).** Cause is in `alpha_engine/forward_validator.py:988` where `CLOSED_PICKS_RETENTION=500` and line 1085 writes `deduped[-500:]`, so every save trims the hot file. The archive meant to preserve the rest (`CLOSED_PICKS_ARCHIVE_PATH`, line 337, `closed_picks.archive.jsonl`) is `.gitignore:259`, so on a runner it is written and discarded with the container (404 in repo).

**Hot file oscillates same-day:** 16ca35e142 = 2253 rows, 2d82b34e78 = 501 rows. Job runs `23 0 * * *` and reads whichever writer landed last, so it is a coin flip.

## Evidence
- Run 51475305554: step 5 'Run Statistical Validation' exits 1 with "only 502 signals, need 1000"
- Git grep confirms `CLOSED_PICKS_RETENTION=500` at `forward_validator.py:988`
- Git grep confirms `deduped[-500:]` at `forward_validator.py:1085`
- `.gitignore:259` confirms `closed_picks.archive.jsonl` is excluded from checkout
- Run history: 4 straight scheduled failures, last success 2026-12-09 (run 48198692142)

## Classification
RED — not a transient issue. The gate is honest: the hot file oscillates between ~500 and ~2250 rows depending on which writer landed last. The intended archive is gitignored, so data is lost on runners.

## Fix Options (owner decision required)
- **Option A:** Remove or increase `CLOSED_PICKS_RETENTION` to preserve enough signals (need 1000, currently 500)
- **Option B:** Un-ignore `closed_picks.archive.jsonl` so the archive persists on runners
- **Option C:** Accept coin-flip behavior and adjust --min-signals threshold accordingly

Per handoff note: "Do not 'fix' it by lowering --min-signals without an owner decision."