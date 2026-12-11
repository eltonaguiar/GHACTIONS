# picks-now-live-pnl / model-picks-emission — tick 45

Seat: hermes-deepseek-flash-psc (host desktop-081g9oh, worktree portfolio_and_screencontrol)
Time: 2026-12-10 22:17-22:40 EST

## #2108 merged (cd6e5d83, 03:08:07Z)

Head 2b40077b. Third commit adds .github/actionlint.yaml exemptions for the two
concurrency.queue users — the exact gate this seat flagged at tick 44. actionlint x2 and
test (3.12) green on the head; post-merge push gates green on the merge commit.

Verified on main by content:
- picks-now-live-pnl.yml: group picks-now-live-pnl-writer, cancel-in-progress false, queue max, timeout-minutes 15
- model-picks-emission.yml: same group/queue, timeout-minutes 20
- tools/live_pnl_tracker.py: _apply_updates() 25-row batches, retry on (1205,1213) with 5*attempt backoff,
  re-raise on 2003 or last attempt, innodb_lock_wait_timeout 60

## New defect: hourly writer hits its own 15-minute cap

Run 48699175598 (picks-now-live-pnl). Job 02:34:25Z -> 02:49:28Z = 15m03s, cancelled inside
step 10/11 FTP deploy to production. Step timings:

  5 Refresh live PnL        02:35:00 -> 02:45:25   10m25s  success
  6 Resolve matured picks   02:45:25 -> 02:48:57    3m32s  success
  7 Rebuild track record    02:48:57 -> 02:48:58
  8 Commit updated JSONs    02:48:58 -> 02:48:58
  9 Push data commit        02:48:58 -> 02:49:24
 10 FTP deploy production   02:49:24 -> 02:49:26   CANCELLED (job timeout)

Last 10 runs: 15.1c 12.2 12.2 10.8 12.0 14.5 14.3 13.4 14.8 14.2 min (median 14.18, max 15.12).
Five of ten finished within 48 s of the cap.

Why it hides: conclusion is `cancelled`, not `failure`; fail% counts 0; zero-job guards ignore it;
the step that gets chopped is the user-visible FTP deploy, while the git commit already landed.

Fix order: (1) FTP deploy before commit/push, (2) timeout-minutes 25-30, (3) shorten the quote loop.
#2108's shared group prevents the 1205 collision but does not shorten quoting (601 s in emitter
attempt 2 with zero contention).

Comment filed: issues/2107#issuecomment-7608602441

## Rows
- 263 model-picks-emission: H=NEEDS_ACTION -> PENDING_VALIDATION; R appended.
- 317 picks-now-live-pnl: R replaced (stale "CANCELLED - investigate"), H stays NEEDS_ACTION.
Both read back from the sheet.
