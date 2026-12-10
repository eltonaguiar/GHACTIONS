# `ci-tests` is not failing — the corpus's 60.7% is a stale export, and the real cost is 81 runner-hours/day

**Measured 2026-12-10T14:43:32Z** from the API across the last 100 `ci-tests` runs.

## The stored numbers

The corpus cost block for `ci-tests` says **849 runs / 14,106 min / 60.73% failure = 8,566 wasted minutes**, and ranks it the
repo's only Q1 row (fails a lot *and* runs often). That block comes from the **2026-12 usage export**, which predates the fixes
applied to this file on 2026-12-09.

## The live numbers

100 runs fetched, **95 completed**, covering `2026-12-10T09:42Z → 14:35Z` (4.9 h):

| | |
|---|---|
| success | **72** |
| cancelled | 23 |
| **failure** | **0** |
| events | 86 `pull_request`, 8 `push`, 1 `schedule` |
| runs/hour | **19.5** |
| median duration | **11.9 min** (p90 14.7, max 16.5) |
| runner-minutes | **995** |
| derived rate | **204 runner-min/hour → ~81.5 runner-hours/day if sustained** |

So the failure half of the Q1 label is **wrong today** — 0 failures in 95 completed runs. The cost half is **understated**:
the export implies ~470 min/day (14,106 ÷ 30), while today's PR storm is running at ~4,776 min/day, **10×** the export's
daily average.

## Why the cost is high, and the one lever left

- **Matrix is already halved.** PR runs use one Python leg; `push`/`schedule` run both (`96ec27ca84`, "trim ci-tests PR
  matrix", 2026-12-09). I was about to propose exactly this and found it already done — which is the fourth time this session a
  fix preceded me. Reading the file first is cheaper than writing the patch.
- **Cancellations cost real minutes.** 23 of 95 starts were superseded by a newer push, burning **98 min** in 4.9 h (median
  3.4 min each). `concurrency: cancel-in-progress` already limits the damage; the waste is the PR push rate itself.
- **Runtime cannot be parallelised yet.** `xdist` was tried and reverted: `-n auto --dist loadfile` finished in **311 s vs 409 s**
  but **7 tests failed that pass serially** (`test_strategy_blocklist_rapid_fire_vsb.py` — one test's fixture mutates the shared
  strategy blocklist another worker reads). The file documents this in the matrix block. **The only safe saving is making those 7
  hermetic first**, which would unlock the measured 24% runtime reduction.

That makes the remaining cost a **test-hermeticity task**, not a workflow-configuration task — and it is an owner decision
because it touches test isolation, not YAML.

## What the corpus does and does not do about it

`build_index.py` derives `priority_quadrant` from the cost CSV, so `ci-tests` will keep publishing as **Q1** until the export is
refreshed. I briefly added a `quadrant_override: Q2` field and **removed it**: no code reads it, so it would be an inert field
that looks like a correction. Instead the row carries `live_metrics` (the measurement above) and a `verdict_note` stating the
staleness. **A published ranking derived from a stated window is honest; one silently overridden is not.**

## Near-miss worth recording

While reading the matrix block I printed lines with `l[:120]` and line 197 appeared as
`... fromJSON('["3.11", "3.12"]')` — **unterminated**, a plausible CI-breaking syntax error. It is not: the real line ends
`... ']) }}'`, and the slice had cut off the closing `}}`. Verified byte-exactly (1 `${{`, 1 `}}`, workflow `state: active`)
before saying anything.

**Rule:** a diagnostic print that truncates can *manufacture* a defect. Slice for readability, then re-read the raw line before
reporting a syntax error — and never report one from a `[:N]` view.

## Validation run

`48567443938` (#2053) was still in **step 13/62** at this timestamp (17 min into a step that takes 29-33). Step 55 pending.
