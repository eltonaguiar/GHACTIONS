# PR #2614 — monitor: `--diagnose` windows for flagged sources

- **Tick:** T319, 2026-12-24 08:55 EST
- **PR:** eltonaguiar/findtorontoevents_antigravity.ca #2614, branch `feat/monitor-diagnosis` @ `8b4e6991c3ea`, base `a7ef6f46ce54`, +367/−11, 4 commits
- **Verdict:** content approved; **do not merge before #2612** — the branch predates the sd-zero fix and still fails the 3.11 leg with values character-identical to run 51588055988.
- **Merged:** no (another seat's branch).

## What the PR does

`tools/auto_shutdown_monitor.py` gains `--diagnose`: for every `HARD_STOP` / `DEMOTE_TO_PAPER` / `ALERT` source it prints the gate's own window beside the last 30 and last 10 closes (n, net %/trade, WR, `path_sigma`, worst close, date span) plus a 14-day recent/older split. `CLOSED_STATUSES` and `DIAGNOSIS_SQL` become single definitions shared by `check_source()` and `diagnose_source()` so the gate and the breakdown cannot read different close sets. The workflow runs with `--diagnose`.

## Verified by execution, not by the PR's numbers

### 1. Suite result reproduces
```
python -m pytest tests/test_auto_shutdown_monitor_drawdown.py -q   # CPython 3.14.9 -> 25 passed
```
Matches the claim of 25 (was 20). Branch checked out in a sparse worktree of the read-only clone.

### 2. The grep gate is genuinely unaffected
`print_diagnosis()` output generated from the **20 flagged sources of a live production run** is 7,635 bytes and contains **zero** occurrences of `HARD_STOP`, `DEMOTE_TO_PAPER`, `ALERT`, `OK`, `RETIRED`, `NO_DATA`. The workflow's `grep -q "HARD_STOP" /tmp/monitor_report.txt` gate therefore still keys only on the summary table. Sample line:

```
alpha_engine
  last 100  n=100 net=-1.359%/trade WR= 31% path_sigma=2.42 worst=-50% 2026-12-10..2026-12-24
  last 30   n= 30 net=-2.339%/trade WR= 43% path_sigma=1.60 worst=-50% 2026-12-20..2026-12-24
  last 10   n= 10 net=+0.262%/trade WR= 60% path_sigma=0.36 worst=-2% 2026-12-23..2026-12-24
  split at last 14 days: recent n=67 net=-0.898%/trade, older n=33 net=-2.297%/trade
```

### 3. Read-only, and the cost fits the job budget
Measured against the real `trading_picks` (170,918 rows, 181 distinct sources) with the branch's patched module:

| phase | queries | wall time |
|---|---|---|
| gate (`check_source` × 181) | 181 | **195.2 s** |
| diagnosis (`diagnose_source` × 20 flagged) | 20 | **18.7 s** |

`monitor` job `timeout-minutes: 10`; checkout + `pip install pymysql` measured well under a minute on the same 3.12 leg. Headroom is intact at today's flagged count (~+0.94 s per extra flagged source). Verdict counts: `HARD_STOP` 10, `DEMOTE_TO_PAPER` 10, `OK` 55, `RETIRED` 33, `NO_DATA` 73. No threshold is written; every new statement is `SELECT`.

### 4. The premise holds on production data
The PR claims "a `HARD_STOP` can rest on one stale cluster". Of the 20 flagged sources, **3 have zero closes inside 14 days**, and 2 of the 10 `HARD_STOP`s are entirely stale:

| source | verdict | last close | recent n (14d) | older n |
|---|---|---|---|---|
| `alpha_engine_fast` | HARD_STOP | 2026-05-25 | **0** | 100 |
| `combined_confidence_strategy` | HARD_STOP | 2026-12-08 | **0** | 100 |
| `ml_bg_system_f` | DEMOTE_TO_PAPER | 2026-06-12 | **0** | 100 |

`ml_bg_system_f`'s entire last-100 window is stamped `2026-06-12..2026-06-12`. Without the breakdown, each of these reads identically to a live bleed such as `alpha_engine` (recent n=67, net −0.898 %/trade). That is the blindness the PR removes, confirmed rather than assumed.

### 5. The blocking problem: no sd-zero fix on the branch
`origin/feat/monitor-diagnosis:tools/auto_shutdown_monitor.py` still has the pre-#2612 `_stdev` (`sd <= 0.0`, no `SD_ZERO_TOL`). Under CPython **3.11.9** the branch's own test file fails:

```
FAILED test_drawdown_path_is_direction_and_order_aware
  AssertionError: assert 2.0176126330619828e+16 == inf
FAILED test_sd_zero_handling
  AssertionError: assert 1.1999987480967054e+16 == inf
2 failed, 23 passed
```

Both floats are character-identical to the two `AssertionError` values quoted from run 51588055988 (main CI red). Under 3.14.9 the same branch is 25 passed — so the PR's green checks are not a counter-example.

**PRs cannot see this:** `.github/workflows/ci-tests.yml` matrix is
`python-version: ${{ github.event_name == 'pull_request' && fromJSON('["3.12"]') || fromJSON('["3.11","3.12"]') }}`
so PR runs are 3.12-only and the 3.11 leg exists only on push to main. Every PR check on #2614 is a 3.12 shard; there is no `test (3.11, …)` entry in its rollup.

### 6. The fix composes cleanly
`git apply` of the #2612 diff onto the #2614 worktree succeeds (3 hunks, offsets 1 line), after which:

```
CPython 3.11.9 -> 31 passed
CPython 3.14.9 -> 31 passed
```

31 = 25 (#2614 feature) + 6 (#2612 pins). So the prescription is mechanical: **merge #2612, then rebase #2614**. No hunk in either file conflicts.

### 7. Secondary observation (not a blocker)
`--json --diagnose` changes the payload shape from a list to `{"sources": […], "diagnosis": […]}`. `git grep` over `origin/main` finds no consumer that passes `--json` (only `daily-scrutiny-engine.yml:37`, which runs the script with no flags), so nothing breaks today — but it is a shape change an operator script could trip on. `json.dumps` is called with `default=str`; `path_sigma` may be `inf`, which serialises as non-standard `Infinity` (pre-existing for the gate rows too).

## Verdict

Approve the content. Merge gate: **#2612 first**. Merging #2614 as-is does not worsen main (main is already red on 3.11 for the same reason) but it does leave the 3.11 leg red and guarantees the reviewer of whichever PR lands second sees a stale-fix branch. After the rebase, 31/31 pass on both interpreters and the feature's own numbers hold on production data.

## Not done

- Did not merge, did not push any branch, no change to repo main.
- Did not review #2605 or #2606 this tick.
- Did not verify the PR body's worked `etf_all_strategies` example against a fixed dataset: live data has drifted (today n=31, net −1.828, WR 3 %, sigma 6.18 vs the body's −1.071 / 23 % / 8.01), so the example is illustrative, not a fixture.
- `git merge-tree` conflict check was unavailable: the read-only clone is depth-2, and `merge-tree` refuses with `fatal: refusing to merge unrelated histories`. Replaced with the patch-applicability test in §6, which is the same question at hunk level.
