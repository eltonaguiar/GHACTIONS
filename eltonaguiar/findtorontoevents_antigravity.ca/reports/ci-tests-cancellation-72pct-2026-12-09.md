# "CI Tests" on main: 72% of push verdicts do not exist — 2026-12-09 (wakeup 11)

## The measurement
Last **40 push runs** of `ci-tests.yml` on main:

| conclusion | count |
|---|---|
| **cancelled** | **29** |
| failure | 7 |
| success | 3 |
| pending | 1 |

**29 of 40 = 72.5% never produced a verdict at all.** So "CI Tests passed on that commit" is
usually not a statement anyone can make from the push check; the check is grey and the run never ran
to completion.

## Why — and why the obvious fix is wrong
`ci-tests.yml` carries a long, dated comment explaining a **2026-12-08T21:57Z reversal**: it used to
use `cancel-in-progress: false` + `queue: max`, and **eleven `pending` runs on main sat with ZERO
jobs** behind a single 38-minute holder (runs 48161644873, 48161660753, 48161683393,
48161701940, 48161720012, 48162649946, 48164839621, 48167157506, 48168648600, 48168663558,
48168676979). The suite is ~8.4 min while code merges every 2-12 min — the queue grew faster than it
drained, so the tip's check could never complete and every "main is red / #1643 open" reading was
stale by construction.

So it now runs **latest-commit-wins** (`cancel-in-progress: true`, no `queue`), on the reasoning that
main is linear and a superseded commit's tree is contained in the tip's.

**That reasoning is sound for a passing verdict and wrong for a failing one.** A failure on commit A
is discarded when commit B cancels A's run; if B is then cancelled by C, and so on, a regression can
stay live as long as the commit stream keeps beating the suite — which, at a commit a minute, is
indefinitely. Failures only surface when the stream pauses for ~8 minutes.

**I am not changing the concurrency design.** `queue: max` was already tried here and made it worse
(11 pending runs, zero jobs). Reverting would re-create a known failure.

## What the real evidence path is
| path | runs observed | cancellable? | trust |
|---|---|---|---|
| push | 40 (29 cancelled) | yes, by the next push | **not evidence** |
| **workflow_dispatch** | **40** | **no — keyed per sha** | **the real verdict** |
| schedule (4-hourly) | **1 ever** (`00:40Z` on `271d1778`, success) | no | new, unproven at scale |

The dispatch path is keyed `${{ github.sha }}` so a push cannot cancel it — that is why runs
`48223273818` and `48224807426` (both dispatch) were trustworthy, and why my "main is red on 8 tests"
statement was sound while a "push check" reading would not have been.

## Consequence for the protocol (step 5, extended)
A validation run must be **a dispatch run** (or the scheduled verdict), and it must be **anchored to a
sha**. On this repository:
- a green "CI Tests" on a push means nothing — it is usually cancelled, not passing;
- a *failure* on a push is real but may describe a commit that no longer exists on the tip;
- the scheduled backstop has run **once**, so it cannot yet be described as an established gate.

Combined with the earlier finding (my run at 03:57:44 picked up `09f34ae9` from 03:56), the rule is:
**cite the run id, the sha it ran, and the sha you meant to test — and if they differ, say so.**

## Current state
Main went red after the 00:40Z scheduled success. Latest dispatch verdict, on `2c17fcad`: **8 failed**
(1 action-pin, since fixed by `1e332cdd`; 3 `test_prereg_bar`, 1 `test_prereg_family_trials_binding`,
3 `test_trade_unit_conformance` — all peer work landed 2026-12-08 23:41 and 2026-12-09 03:56). A fresh
dispatch verdict on the current tip is queued rather than assumed.
