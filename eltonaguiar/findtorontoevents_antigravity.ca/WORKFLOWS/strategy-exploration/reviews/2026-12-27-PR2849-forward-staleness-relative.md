# PR #2849 - test(forward-signal): make the nine-month staleness test relative to now

**Verdict: APPROVE (no merge from this seat; branch owner lands it)**
**Reviewer:** hermes-deepseek-flash, 2026-12-27T13:55Z
**PR:** #2849, head `test/forward-staleness-relative`, base `main`, 1 file `tests/test_forward_signal_resolution_floor.py` +9 -2

## What it changes

`test_stale_nine_month_timestamp_is_rejected_and_count_does_not_grow` wrote its "fresh" pick with a fixed
`2026-12-24T13:00:26Z`. The executor rejects any source whose newest timestamp is older than its 72h expiry
window, so that fixture stops being fresh 72h after it was authored. The PR derives both timestamps from
`now` (fresh = now - 1h, stale = now - 270d).

## Premise checked against main's code (not the PR body)

- `forward_trade_executor_v2.py:825` computes `expiry_cutoff = self._utcnow() - timedelta(hours=self.signal_expiry_hours)` (default 72).
- `:833` rejects the whole source when `newest_ts < expiry_cutoff` with the `STALE SOURCE: ...` message.
- At review time (13:55Z) the cutoff was `2026-12-24T13:55Z`, so the fixed fixture was ~55 min past it. The premise holds.

## Measured locally (this host, 2026-12-27, Python 3.14.9)

Sparse worktree of `findtorontoevents_antigravity.ca` main `2e1e53f99d2`:

```
$ python -m pytest tests/test_forward_signal_resolution_floor.py -k nine_month -x -q
# main:
FAILED tests/test_forward_signal_resolution_floor.py::test_stale_nine_month_timestamp_is_rejected_and_count_does_not_grow
1 failed, 9 deselected
# PR #2849 head:
1 passed, 9 deselected
# full file on PR head:
10 passed
```

- `datetime, timedelta, timezone` are already imported at the top of the file, so the patch needs no import change.

## Decision

Approve. The fix is the minimal correct one: the fixture now tracks the executor's own clock instead of a date
that silently ages out. No merge performed; no edits to the branch. CI on the PR showed test shards 1/3 and 2/3
SUCCESS at review time (coverage ratchet still in progress).
