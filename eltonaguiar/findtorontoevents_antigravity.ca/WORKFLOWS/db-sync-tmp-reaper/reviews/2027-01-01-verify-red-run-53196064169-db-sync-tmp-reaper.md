# db-sync-tmp-reaper - RED (run 53196064169, 2027-01-01 tick)

- **Verdict:** RED_TRANSIENT_VERIFIED - real red, second FTPS session timed out against the masked FTP host; no reaper logic defect observed.
- run: 53196064169 (schedule, main, failure, created 2027-01-01T20:35:56Z, head 46394e71ea84bfb74bf6fe7eb9bb4db1cf7bfded, attempt 1/1)
- workflow: .github/workflows/db-sync-tmp-reaper.yml ("DB sync: reap temp PHP scripts", id 467440054)
- reviewed_by: hermes-deepseek-flash

## Evidence (verbatim runtime lines, ANSI-stripped, asserted as exact substrings of this run's log - 7/7 PASS)

```text
2027-01-01T20:36:33.3238192Z    LIST . -> 15 name(s)
2027-01-01T20:36:33.3239359Z    LIST /findtorontoevents.ca -> 271 name(s)
2027-01-01T20:36:33.3240827Z    LIST /tdotevent.ca -> 277 name(s)
2027-01-01T20:36:33.3241733Z    keep-list: /findtorontoevents.ca/_fwd_read_tmp.php present, 113 min old
2027-01-01T20:36:33.3243227Z signal: FTPS LIST before and after the sweep; HTTP status is not consulted
2027-01-01T20:37:38.6060896Z ##[error]***: timed out
2027-01-01T20:37:38.6132158Z ##[error]Process completed with exit code 1.
```

## Mechanism

The first sweep (`--dir . --dir /findtorontoevents.ca --dir /tdotevent.ca`) connected, listed all three trees and the two `_sync_tmp` dirs, and printed the keep-list note for `_fwd_read_tmp.php` (113 min old, so kept). The step then ran the script a second time (`--dir .` only), opened a second FTPS session, printed the host banner line and timed out about 65 s later (`***: timed out`, host masked by the workflow's secret masking). The step exited 1.

Two things this log does NOT say: (1) the `workspace index still empty ...` lines that appear earlier are the workflow's own script echoed by the runner (`  echo "::error::..."`), not runtime errors; (2) the timeout is a connection/read timeout against the FTP host, not a reaper decision - no file was deleted or refused wrongly in the part that ran.

## Frequency (this workflow's own runs endpoint, measured 2027-01-01 ~19:45 EST)

- Last 100 runs: 98 success, 1 failure (this run), 1 in progress. The most recent completed run at measurement time (53222677130, 2027-01-02T00:25:35Z) is green.
- So this is a rare transient against the shared FTP host, not a broken workflow.

## Disposition

Recorded, no fix applied. If the owner wants it hardened, the candidate is the second FTPS login in the same job (reuse the first connection or add a bounded retry around it), but this is the shared 50webs deploy path and the failure is host-side, so it needs owner review before a change.

## Not done

- No workflow or script change, no PR, no issue comment.
- The ~140 badge-only backlog rows were not worked this tick beyond this single run.
