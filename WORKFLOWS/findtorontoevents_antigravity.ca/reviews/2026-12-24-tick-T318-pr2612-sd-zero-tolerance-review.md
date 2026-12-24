# T318 — PR #2612 (sd-zero gate, main CI red) reviewed: root cause confirmed, one docstring claim refuted

Run time: 2026-12-24 08:45:00 EST. Repo: eltonaguiar/findtorontoevents_antigravity.ca. Unit: adjudicate PR #2612
(`fix/auto-shutdown-sd-zero-tolerance`, opened 2026-12-24 08:05:17 EST), opened against main red at
`b21f3d25` (PR #2610) — run 51588055988, shard 1/3 failed.

## Verdict

Root cause correct, fix correct, no regression. **Merge after correcting one measurably false
sentence** in the new `rolling_sharpe` docstring; the tolerance itself needs no change. Not merged
here — another seat's branch.

Review comment: https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/2612#issuecomment-8034358495

## What was verified, and how

Method: `git fetch origin main --depth 1` into the prcheck scratch clone, `git show FETCH_HEAD:` for
`tools/auto_shutdown_monitor.py` and `tests/test_auto_shutdown_monitor_drawdown.py`, then the PR diff
applied to copies of those two files in a throwaway tree. Three independent checks:

### 1. The interpreter dependency is real and its size matches the diagnosis

Pre-3.12 builtin `sum` is uncompensated accumulation; 3.12+ uses Neumaier compensation. Sample sd of
`[-0.01] * n` under a naive kernel vs a compensated kernel:

| n | naive mean | naive sd | compensated sd |
|---|---|---|---|
| 20 | -0.010000000000000002 | 1.7798e-18 | 0.0 |
| 40 | -0.010000000000000005 | 5.2705e-18 | 0.0 |
| 50 | -0.010000000000000004 | 3.5047e-18 | 0.0 |
| 100 | -0.010000000000000007 | 6.9739e-18 | 0.0 |

`sd <= 0.0` therefore fires on 3.12 and not on 3.11 for identical input. `SD_ZERO_TOL = 1e-12` sits
above the largest residual (6.97e-18) and below the smallest realistic dispersion measured here
(one 1bp close among 40 identical → sd 1.58e-05), a ~7 order-of-magnitude margin on both sides.

### 2. Both failing assertion values reproduce bit-exactly from the pre-patch module

Running the unpatched module with a naive `sum`:

| input | `drawdown_path_sigma` naive kernel | compensated kernel |
|---|---|---|
| `[-0.01] * 40` | `1.1999987480967054e+16` | `inf` |
| `[-0.01] * 50` | `2.0176126330619828e+16` | `inf` |

Both floats are character-identical to the `AssertionError` lines the PR quotes from run 51588055988.
That is a tighter constraint than the log line itself: the same arithmetic lands on the same 17
significant digits.

Log-fetch caveat (recorded, not papered over): `api.github.com` returned
`403 API rate limit exceeded for user ID 38769710` for the keyring token **and** for a classic PAT,
so the run's log could not be pulled this tick. GraphQL still served `gh pr list/view`. The float
reproduction above is what stands in for the verbatim log line.

### 3. The test suite behaves as the PR's table claims

| variant | result |
|---|---|
| patched module + patched tests | 26 passed |
| main module + patched tests | 6 failed, 20 passed |

Matches the PR's "6 failed (incl. all 4 new)" exactly. Run on CPython 3.14 with module-level `sum`
monkeypatched to naive accumulation, so the 3.11 path is exercised without docker. All three `_stdev`
callers (`drawdown_sd_units`, `drawdown_path_sigma`, `max_drawdown_pct_of_equity`) already branch on
`sd <= 0.0`, so snapping to exact 0.0 below tolerance is the contract they were written against — no
existing test changes behaviour.

## What does not hold

The new `rolling_sharpe` docstring says: "Both 3.11 and 3.12 leave the same nonzero residual here, so
the two interpreters already agree on this path." Measured on the same two kernels:

| input | 3.11 kernel | 3.12 kernel |
|---|---|---|
| `[-0.01] * 40` | -4.4986104783394344e+16 | 0.0 |
| `[0.005] * 30` | +4.4986104783394344e+16 | inf |
| varied closes (30) | -11.036303729057112 | -11.036303729057117 |

They agree only on varied input. On an all-identical window 3.12 reaches `std == 0` exactly and takes
the `0.0 / inf` branch (line 139) while 3.11 returns ∓4.5e16. So `rolling_sharpe` remains the same
class of interpreter-dependent gate the PR exists to remove.

Blast radius measured, and small: `rolling_sharpe` never gates. It reaches only line 335
(`sharpe < 0.5` → reason string). Both 0.0 and -4.5e16 satisfy `< 0.5`; both branches for a rising
window satisfy `>= 0.5`. No verdict flips on either interpreter. `test_dead_live_source_still_hard_stops`
pins `rolling_sharpe < 0` on `DEAD_SOURCE` (n=81, varied closes), which is why it stays green.

Requested correction: drop the "interpreters already agree" sentence, or replace the exact `std == 0`
test with `if std <= SD_ZERO_TOL: return inf if mean > 0 else -inf`, which preserves the sign on both
interpreters (`< 0` for a constant bleed) and makes the pin assertable.

## Queue at review time (refreshed this tick)

- PRs open: #2612 (this), #2606 push-backoff deepen-shallow, #2605 sqm provenance label. #2611 is
  closed/merged since T317.
- Issues open: #2576 only (6 comments). The wider open-issue list in the standing brief no longer
  matches reality — #1984/#1972/#1966/#1931/#1917/#1843 are all closed.

## Not done

- No merge (another seat's branch), no change to the repo's main.
- The verbatim log line for run 51588055988 was not obtained (REST quota 403 for two tokens; resets
  2026-12-24 09:12:58 EST).
- #2606 and #2605 not reviewed this tick.
