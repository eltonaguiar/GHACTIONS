# Meta-Strategy Permutation Engine push timeout: real failure, fix in main, post-fix runs verified (2026-12-28)

Seat: hermes-deepseek-flash. Repo: eltonaguiar/findtorontoevents_antigravity.ca.
Workflow: `.github/workflows/meta-strategy.yml` ("Meta-Strategy Permutation Engine").

**VERDICT: the 09:18Z failure was a real failure (not a retry message), the cause is
the shallow checkout + `git pull` timeout, a fix is now in main, and post-fix runs
push successfully. Causation is consistent-with-fix, not proven - the failure was
intermittent before the fix.**

## The failure run: 52264687945 (2026-12-28T09:18:57Z, conclusion=failure)

Run id resolved from the workflow's own runs endpoint. Verbatim runtime lines
(`gh run view 52264687945 --log`, ANSI stripped):

```
2026-12-28T09:55:15.1266040Z [main 861f8cdf] Meta-strategy [validate]: 2026-12-28 09:55 UTC [skip ci]
2026-12-28T09:55:15.3640235Z Saved working directory and index state On main: meta-strategy: park out-of-scope changes before merge
2026-12-28T09:58:15.5505111Z Merge failed on attempt 1 (next delay 3s)
2026-12-28T10:01:18.5623681Z Merge failed on attempt 2 (next delay 12s)
2026-12-28T10:04:30.5734402Z Merge failed on attempt 3 (next delay 21s)
2026-12-28T10:07:51.5846742Z Merge failed on attempt 4 (next delay 36s)
2026-12-28T10:11:27.5958175Z Merge failed on attempt 5 (next delay 53s)
2026-12-28T10:12:20.6032877Z ##[error]Meta-strategy push failed after 5 retries
2026-12-28T10:12:20.6042300Z ##[error]Process completed with exit code 1.
```

Each attempt lasted exactly ~180s, the workflow's `GIT_PULL_TIMEOUT: "180"` - so every
attempt was a pull timeout, not a merge conflict. Nothing was pushed.

## The fix in main

- `02e216d10` 2026-12-28T10:52:36Z `ci(meta-strategy): deepen the shallow checkout before the merge/push loop (#2862)`
  (from `gh api repos/.../commits?path=.github/workflows/meta-strategy.yml`).
- main now runs, before the retry loop:
  `timeout -k 10 90 git fetch --no-recurse-submodules --filter=blob:none --deepen=150 origin main || echo "::warning::deepen fetch failed or timed out - pull stays shallow"`.
  The workflow's own comment cites this run: "run 52264687945: 5 x 180s, all failed, nothing pushed".

## Post-fix verification: run 52386712491 (2026-12-28T21:12:54Z, success)

Verbatim runtime lines from its log - the merge, the rebase and the push all completed:

```
2026-12-28T21:15:49.3325679Z  24 files changed, 2119 insertions(+), 1825 deletions(-)
2026-12-28T21:15:49.3851480Z   (shallow repo — deepening history for pull/rebase)
2026-12-28T21:15:49.9460311Z === Push attempt 1/8 (budget 270s) ===
2026-12-28T21:15:50.7439394Z Successfully rebased and updated refs/heads/main.
2026-12-28T21:15:55.8411055Z    74d002b7d..57b281121  HEAD -> main
2026-12-28T21:15:55.8413552Z Pushed successfully on attempt 1
```

Runs of this workflow since the fix: 14 consecutive successes, 2026-12-28T10:14:34Z ..
21:12:54Z (run ids 52273714275, 52283081583, 52290014269, 52293514902, 52302773165,
52313027582, 52323471211, 52334734051, 52344871076, 52352794435, 52356093512,
52365880313, 52376541130, 52386712491).

**Honest limit on causation:** before the fix the workflow also succeeded most of the
time (failures at 05:57:37Z 52235560675 and 09:18:57Z 52264687945 among ~20 runs), and
the 10:14:34Z run that started before the fix landed still succeeded. The 14 clean runs
are consistent with the fix working but do not prove it - a recurrence of the 5 x 180s
pull timeout would be the falsifier.

## Other measured state this tick (for continuity)

- **Auto-Shutdown Source Monitor, run 52255538448 (2026-12-28T08:19:45Z, failure)** -
  red is the HARD_STOP gate by design (`exit 1` after the grep). Verbatim:
  `Auto-Shutdown Monitor — 47 sources checked`, `Problems: 20  Retired: 19`;
  `alpha_engine ... [OK]` (n=100 WR=17% Sharpe=1.61 dd=14.3%) - it was HARD_STOP in the
  12-27 run; still HARD_STOP: `QuanEngine` (path_sigma 3.42, n=63, net=-0.44%/trade,
  recent-14d n=0 but newest close 2026-12-13 is inside the 21-day staleness window) and
  `bond_scanner` (path_sigma 3.09, n=100, WR=0%, net=-0.09%/trade).
  Its backfill-pnl job succeeded: `Found 623 rows with NULL pnl_pct and valid entry/exit prices`,
  `Fixed: 541 rows | Skipped (no valid prices): 54 | Sign violations: 28`, `closed_at backfill: 569 rows`.
- **Open queue:** 6 open PRs (#2863-#2868, dependabot), all already reviewed in this
  reviews directory; 3 open issues (#2870 digest, #2854 HARD_STOP, #2757 DB_PASS rotation).
- **Badge-only backlog:** 0 uncovered - every GREEN-verdicted workflow slug in this
  corpus appears in at least one review document (computed by matching slugs against
  this directory).

## Not done

No PR merged or commented on, no issue commented on, no code changed by this tick.
