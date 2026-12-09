# ci-tests on main: 8 failed -> 1 fixed by me, 7 are in-flight peer work — 2026-12-09 wakeup 8

## What the run says
Run **48224807426**, head **`2c17fcad`**, both jobs (3.11 / 3.12):
```
8 failed, 10317 passed, 68 skipped, 87 deselected, 2 xfailed, 1 xpassed, 4 warnings in 293.83s (0:04:53)
```

**Both of my fixes are verified by this run — neither test appears in the failure list:**
- `test_real_repository_guard_fails_when_pythonpath_is_stripped` (`87669c43`) — gone
- `test_panel_freshness_gate.py::test_workflow_publishes_the_table_and_fails_the_run` (`2c17fcad`) — gone

## The 8 failures, classified

| test | cause | owner |
|---|---|---|
| `test_action_pin_baseline.py::test_no_workflow_pins_a_tracked_action_below_its_floor` | `prereg-denominator-guard.yml:40 actions/checkout@v6`, `:42 actions/setup-python@v6` vs floor v7 | **fixed here** (`1e332cdd`) |
| `test_prereg_bar.py` x3 | `KeyError: 'family_bars'`; `--check passed a registry it cannot price`; `assert 2 == 1` | prereg author |
| `test_prereg_family_trials_binding.py::test_page_does_not_turn_a_missing_hurdle_into_zero` | page renders a number where it must render `UNKNOWN` | prereg author |
| `test_trade_unit_conformance.py` x3 | forward runner: round trips when a generator emits legs; pins its n; refuses a registry without the unit | trade-unit author |

The prereg tests were landed by `c1e400d7` (2026-12-08 23:41) and `09f34ae9` (2026-12-09 03:56). Their
own docstring says case **H renderer e2e** expects `main()` to write **`family_bars`** — the key the
renderer does not emit. Same shape as before: **the assertion runs ahead of the artifact.**

## Fixed here: `1e332cdd`
Bumped both pins to v7. Verified by **contents API read-back** (not raw.githubusercontent, which served
a stale `@v6` copy for the first minute): `checkout@v7` true, `setup-python@v7` true, `@v6` remaining
false, blob `9f3e715239f2`.

Swept all **442** stored workflows against `MIN_MAJOR` (cache 6, checkout 7, deploy-pages 5,
download-artifact 8, github-script 9, setup-node 7, setup-python 7, upload-artifact 6,
upload-pages-artifact 5): **14 hits, and all 14 are `.retired` residue** — `battle_test.yml.retired`,
`ml-battleground-{a,b,abc-pilots}.yml.retired`, `bt-backtest-trades-sync-2` (not on main at all).
**Zero pin violations in the active estate.**

## Protocol gap this exposed — validation runs race the branch
My run started 03:57:44. Commit `09f34ae9` landed **03:56**, and `ccba9cc6` (PR #1724) at 03:58.
So a "validation" run on this repo routinely contains **other people's commits from the last few
minutes**, and attributing its verdict to your own change is wrong in both directions:
it can invent a regression you did not cause, and it can mask one you did.

**Add to step 5 of the protocol:** record `head_sha`, and before reading a verdict, check it against the
commit you intended to test. On a repo taking a commit a minute, a fresh run id is not enough — the
run must be anchored to a sha, and if the sha differs you say so instead of claiming the fix failed.
That is exactly how this iteration read: the first glance said "still failing", and the failure list
said both of my tests pass.
