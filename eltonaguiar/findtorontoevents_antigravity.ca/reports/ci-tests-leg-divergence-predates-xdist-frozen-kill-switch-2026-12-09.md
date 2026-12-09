# The 3.11/3.12 divergence predates xdist — it was the frozen kill switch — 2026-12-09 (wakeup 91)

## What I expected vs what the data says
The xdist experiment (`48263116277`) was 3.11 green / 3.12 red, and I attributed that to parallelism. Reading
`48263937280` (PR head `5e886deb`, 08:45) shows the same failure **under the serial matrix**:

| run | head | matrix | 3.11 | 3.12 |
|---|---|---|---|---|
| `48263116277` | `3a7ac772` | xdist | success | **failure** |
| `48263937280` | `5e886deb` | serial | **10362 passed** | **10 failed** |
| `48263946153` | (08:45) | serial | cancelled | **failure** |
| `48265546211` | `c3f99551` | serial, **post-fix** | success | success |

The three failing legs fail the same assertions:

```
FAILED test_strategy_blocklist_rapid_fire_vsb.py::test_rapid_fire_vsb_pick_blocked_by_default
  AssertionError: assert 'commodity-inverse-kill' == 'retired-composite'
FAILED test_strategy_blocklist_rapid_fire_vsb.py::test_rapid_fire_vsb_kill_can_be_disabled_via_env
  AssertionError: assert True is False
```

So the interpreter legs diverged **before** xdist existed, on a plain `pull_request` run. xdist did not create the
failure; it changed the file distribution and made an existing order-dependence fire more reliably.

## Why 3.12 and not 3.11
`alpha_engine/commodity_kill_switch.py:44` froze `COMMODITY_INVERSE_KILL_DISABLED` at import. The reason string then
depends on **when that module was first imported relative to env manipulation** — i.e. on collection order, which is
not identical across interpreters. Serially the two legs can still disagree, and here they did: `10362 passed` on
3.11 in 614.75 s against `10 failed` on 3.12 in 343.88 s.

`c3f99551538a` replaced the constant with a call-time read. Divergence after it:

| phase | completed runs with jobs | leg-divergent |
|---|---|---|
| pre-fix (≤08:53) | 11 | **3** |
| post-fix (≥08:55) | 1 | **0** |

**Caveat, stated plainly: the post-fix sample is n=1.** One green run with both legs agreeing is consistent with the
fix, not proof of it. The stronger claim available today is narrower and still useful: *the divergence was not
caused by xdist*, because it reproduced on the serial matrix.

## Two secondary observations from the same run
- **10 failures included 3 `ImportError: module audit_trail.dashboard_generator not in sys.modules`** plus 3 errors —
  a separate import/reload hazard in the dashboard-hint tests, not the kill switch. Worth its own look.
- **Leg durations swing widely on identical work**: 3.11 614.75 s here versus 409 s on the green run 90 minutes
  earlier, and 3.12 343.88 s versus 12.00 min in the job timeline of `48260185768`. Runner contention, not code —
  which is the other reason a 14-minute gate cannot reliably finish before the next merge.
