# genome-daily-pipeline — SILENT_FAILURE (was GREEN_VERIFIED)

**Run:** 48371911012 (2026-12-09T18:17:00Z, `schedule`, `main`, conclusion: **success**)
**Verdict changed:** GREEN_VERIFIED -> SILENT_FAILURE. The FTP deploy fails authentication and the run is green.

## Cited log (end of the `deploy-to-ftp` job, 18:40:36Z)

```
----------------------  full error below  ----------------------
FTPError: 530 Login authentication failed
    at FTPContext._onControlSocketData (/home/runner/work/_actions/SamKirkland/FTP-Deploy-Action/…/dist/index.js:…)
    at TLSSocket.<anonymous> (…/index.js:5117:44)
  code: 530
}
##[error]FTPError: 530 Login authentication failed
Post job cleanup.
```

**530 = not logged in.** The deploy did not authenticate, the action emitted `::error`, and the next line is
"Post job cleanup" — the job is over.

## Yet every level reports success

| level | reported |
|---|---|
| run 48371911012 | **success** |
| job `deploy-to-ftp` | **success** |
| step `Deploy to tdotevent.ca` | **success** |

The YAML puts `continue-on-error` on the second FTP deploy (the `tdotevent.ca` one), so its failure is swallowed
and the run concludes green. The first host's deploy (step 3) reports success and is not the one that errored.

## Output chain

One of the two deploys silently did not happen: the genome data reached `findtorontoevents.ca` and **not**
`tdotevent.ca`. `output_chain.state = partial-api` — a partial publish reported as a full one.

## Second finding: the log itself

**905,184 lines / 147.5 MB** for one run. At ~75 runs in the window that is a very large amount of retained log
for a pipeline whose deploy line is at the far end of it. A 147 MB log is also why nobody noticed the 530: the
error is 900,000 lines deep.

## The fix, in the workflow

Either put `continue-on-error` on both deploys (explicitly accepting partial publication) and print a summary
line naming which host failed, or remove it from the second deploy so a 530 fails the run. A silent half-deploy is
the worst of the three options.

## What the next run must show

`FTPError` absent from the log, or a red run naming the host that failed to authenticate. `##[error]` with a green
conclusion is the defect.
