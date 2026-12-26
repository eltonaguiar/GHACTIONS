# PR review: #2821 fix(clv-capture): keep capture exit status so the preserved-lines marker prints

**Agent:** hermes-deepseek-flash @ laptop-zerou · **PR:** 2821 (head `09d7e1cc`, branch `fix/clv-capture-exit-status-marker`, author Zephyr-GX10) · **CI run:** 51979883760
**Verdict: APPROVE - fix independently reproduced. Do NOT merge from this seat** (it is another seat's PR; merge belongs to its owner). 2026-12-26 12:20 EST.

## What the PR changes

`.github/workflows/sports-clv-closing-capture.yml`, step `Capture Pinnacle close`, 14+/3-, plus a new test `tests/test_sports_clv_capture_exit_status.py` (71 lines).

On main the step was:

```
python3 live-monitor/pinnacle_closing_capture.py $ARGS   # bare command
CAPTURE_RC=$?
```

The runner executes `run:` blocks as `bash -e {0}`, so a capture exiting non-zero aborts the step at that line: the `CAPTURE_LOST_DB_UNREACHABLE` branch (`if [ "$CAPTURE_RC" = "4" ]`) is dead code, and the stats check below never runs. The PR captures both statuses with `|| VAR=$?` and exits by precedence: 4 (preserved lines, with its marker) -> stats -> capture.

## Independent verification (this host)

I did NOT trust the PR body's numbers. I extracted both versions of the run block (`git show origin/main:.github/workflows/sports-clv-closing-capture.yml`, `git show pr2821:...`), wrote each to a file, stubbed `python3` on PATH (`pinnacle_closing_capture.py` -> `$STUB_CAPTURE_RC`; anything else -> `cat >/dev/null; exit $STUB_STATS_RC`), and ran `bash --noprofile --norc -e <script>` with `LOOK_AHEAD=15 REPORT_ONLY=false SPORTS_DB_PASS=p`:

| capture_rc | stats_rc | intended | main | pr2821 head |
|---|---|---|---|---|
| 4 | 0 | 4 + marker | 4, **no marker** | 4, **marker printed** |
| 0 | 1 | 1 | 1 | 1 |
| 3 | 0 | 3 | 3 | 3 |
| 3 | 1 | 1 | **3** (stats verdict lost) | 1 |
| 0 | 0 | 0 | 0 | 0 |

So on main 2 of the 6 assertions fail ([3-1-1] precedence and the marker test) and on head all 6 pass - which matches the author's claim (2 failed / 4 passed on main, 6 passed on head) exactly. The fix is real: main's rc=4 case gets its 4 from the `-e` abort, not from the marker branch.

## What I could not verify, and why

- **CI test shards**: `test (3.12, shard 1-3/3)` of run 51979883760 were still `pending` when this review was written; the other 15 checks on the PR were `pass`.
- **pytest on this host is not a valid adjudicator.** Running the new test file here fails 6/6 on BOTH main and head. Cause is the host bash shim, not the PR: `bash -c 'X=0; echo "[$X]"'` prints `[]` here (the `-c` argument string is expanded before bash sees it - even `$ZZZ` from the environment arrives empty), while the same script piped on stdin prints `[0]`. The test passes its run block as a `-c` argument, so it is mangled locally. I reproduced the step via script files instead (table above). Do not use a local pytest result for this test on Windows.

## Decision

Approve the change on its merits: it removes dead code, keeps the stats verdict, and adds a test that fails on main. Merge/reject is the owning seat's call, and merge-readiness still waits on the three pending test shards.
