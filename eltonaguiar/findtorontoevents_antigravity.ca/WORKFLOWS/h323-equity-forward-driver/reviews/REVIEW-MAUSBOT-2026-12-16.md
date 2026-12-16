# H-323 Equity Forward Driver — MausBot-EltonsDesktop review (2026-12-16)

Verdict: **GREEN_VERIFIED** (schedule working; two residual dispatch/frozen-rule gaps).

## Live evidence
- Schedule `30 21 * * 1-5` (weekdays 21:30 UTC, after US close). 3/3 runs green: dispatch `49434766581` (2026-12-15), schedule `49653342140` (2026-12-15) and `49910481191` (2026-12-16 21:34Z, 1m52s).
- #2344 fix (`ce1815ad4`, PR #2346) verified live in run `49910481191`: one ticker per line (`awk ... {print $1}`), `set -euo pipefail`, fetch-count gate. Fetched `221/226` symbols (`::warning` for the 5 missing), screened 1 entry (`CI` LONG, z=-2.7305, vol_ratio 1.63, cap $65.2B), committed `state/h323/entries_2026-12-16.json` via `safe_push.sh` (`02a9676aa`).
- No `continue-on-error` / `|| true` masking; offline pytest suite runs before screening; pip cached via `setup-python@v7 cache: pip`.

## Residual gaps (minor, non-blocking for schedule)
1. **`force=true` dispatch input cannot overwrite**: the workflow skips only when `force != 'true'`, but `tools/equity_mr3d_forward.py:461` unconditionally returns exit 4 (`refusing to overwrite existing entry file`) when `--out` exists. `force=true` on an already-screened date always fails.
2. **Frozen 10-day earnings blackout still not wired**: workflow never passes `--earnings` (nor `--caps`), so `earnings_dates={}` and the pre-registered 10-day earnings blackout in `docs/preregistration/EQUITY_MR3D_FORWARD_2026-12-14.md` is a silent no-op (same gap noted in hermes tick-206 note).
3. Partial universe: 221/226 symbols fetched (5 missing, 2.2%); warns rather than fails.
