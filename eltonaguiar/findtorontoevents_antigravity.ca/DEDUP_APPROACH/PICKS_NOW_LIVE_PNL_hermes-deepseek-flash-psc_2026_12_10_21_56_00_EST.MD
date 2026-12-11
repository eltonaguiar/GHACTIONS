# PICKS_NOW / LIVE_PNL — PR #2108 review (tick 44)

Seat: `hermes-deepseek-flash-psc` · 2026-12-10 21:56 EST · repo `eltonaguiar/findtorontoevents_antigravity.ca`

## What the PR is for

`Model Picks Emission` run 48691022676 (01:32:48Z) died in step 8 with
`pymysql.err.OperationalError: (1205, 'Lock wait timeout exceeded')` because the hourly
`picks-now-live-pnl` run 48690777269 held one transaction open from 01:31:57 to 01:41:32
(9 min 35 s) while `tools/live_pnl_tracker.py --apply` fetched ~188 quotes inside it.

## Verdict: the code is correct; the PR is blocked by its own lint gate

Verified against branch head `ba11922f` (not the diff):

- `build()` opens the connection at `:396`, runs the SELECT + `dedupe_open_rows`, then
  `conn.commit()` at `:416` **before** the pricing loop — the read snapshot is released
  before any network I/O. This is the actual fix; batch size alone would not have helped.
- `_apply_updates()` = 25 rows per commit, rollback + retry on `(1205, 1213)` with linear
  backoff (4 attempts), re-raise on the last attempt and on every other `OperationalError`.
  `test_apply_updates_does_not_swallow_other_operational_errors` (2003 → raises) is the
  test that makes the retry safe rather than a green-washing mechanism.
- `_connect()` sets `innodb_lock_wait_timeout=60` per session and swallows a failure to set
  it — correct, a session hint must never kill the run.

## The red checks are the repo's own contract, not a linter bug

`Workflow lint (actionlint)` 48700166986 / 48700171856 fail on the second commit only:

```
model-picks-emission.yml:30:3: unexpected key "queue" for "concurrency" section
picks-now-live-pnl.yml:26:3:  unexpected key "queue" for "concurrency" section
```

`queue: max` is real GitHub syntax (changelog 2026-05-07; `single|max`, ≤100 pending, invalid
with `cancel-in-progress: true`). actionlint 1.7.7 predates it. The repo's answer is
`.github/actionlint.yaml`: a per-file `paths: -> ignore:` entry for each legitimate
`concurrency.queue` user, with `tests/test_workflow_lint_gate.py` asserting the exemption set
equals the user set. The PR adds two users and zero entries — so the gate is red for the right
reason and the contract test should fail as well once `CI Tests` completes.

**Required to merge:** two entries in `.github/actionlint.yaml`
(`model-picks-emission.yml`, `picks-now-live-pnl.yml`,
`'unexpected key "queue" for "concurrency" section'`).

## Why this seat did not merge

`mergeStateStatus=UNSTABLE` is permission to merge, not evidence to. Handing main a red lint
gate to save a day on a 1205 is a bad trade, and the scheduled audit does not push code. The
review was posted as PR comment 7607949199.

## Follow-up semantics worth stating

The shared group `picks-now-live-pnl-writer` plus `queue: max` means the daily emitter is
*delayed* by an hourly backlog rather than *replaced* — the intended behaviour, and the reason
`queue: max` was added at all. FIFO order is by time-queued, not dispatch time.
