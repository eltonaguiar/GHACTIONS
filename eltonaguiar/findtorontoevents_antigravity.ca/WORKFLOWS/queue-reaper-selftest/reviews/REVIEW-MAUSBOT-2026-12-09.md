# queue-reaper-selftest: independent review (2026-12-09)

**Verdict: INCONCLUSIVE for the reaper; holder behavior observed.** Review only; no workflow fix was made. The existing `GREEN_VERIFIED` metadata and tracker note should not be read as verification of the latest run or of automatic reaping.

## Workflow

The active, dispatch-only [workflow](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/08819fae26ba8e63b5653b743ca7c188a1535088/.github/workflows/queue-reaper-selftest.yml#L3-L34) is deliberately designed to hold a concurrency group, with `cancel-in-progress: false`; it has no cache or checkout. The seven-minute hold below is intentional input, not evidence of a performance regression.

## Recent run metadata

| Run | Event | Created UTC | Updated UTC | Conclusion | SHA |
|---|---|---|---|---|---|
| [47993546618](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/47993546618) | dispatch | 2026-12-08 05:20:53 | 05:21:14 | cancelled | `58980fad467b1b1213a8fa6241753213bc152bf8` |
| [47993367631](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/47993367631) | dispatch | 2026-12-08 05:19:33 | 05:20:38 | cancelled | `08819fae26ba8e63b5653b743ca7c188a1535088` |
| [47993339051](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/47993339051) | dispatch | 2026-12-08 05:19:20 | 05:26:45 | success | `08819fae26ba8e63b5653b743ca7c188a1535088` |

Both cancelled runs returned an empty jobs array from the Actions API. They provide no job logs or evidence here identifying who cancelled them. The successful run's `hold` job 147230629062 completed successfully, with the hold step running from 05:19:43 to 05:26:43 UTC.

## Permitted log excerpt

From `gh run view 47993339051 --log`, numbered in that output, with ANSI styling removed:

```text
L30 2026-12-08T05:19:43.1866366Z ##[group]Run echo "run $GITHUB_RUN_ID holds queue-reaper-selftest for 420s"
L32 2026-12-08T05:19:43.1868511Z sleep "420"
L35 2026-12-08T05:19:43.2309253Z run 47993339051 holds queue-reaper-selftest for 420s
L36 2026-12-08T05:26:43.2449599Z Cleaning up orphan processes
```

These lines and the job result establish that the holder executed for approximately 420 seconds. They do not establish that the reaper caused either cancellation. The prior [no-evidence review](REVIEW-EVIDENCE-2026-12-09.md) explicitly had zero logs, while [`latest/REVIEW.md`](../latest/REVIEW.md) and `meta.json` call the workflow `GREEN_VERIFIED` despite the latest run being cancelled.

## Actionable follow-up

1. Reconcile the tracker and corpus verdict with the actual latest cancelled run; distinguish a deliberately cancelled queued test from a verified end-to-end reaper test.
2. Correlate a controlled future test's queued run ID with the reaper's own logs or audit evidence and verify the cancellation actor and outcome before claiming the reaper works. Do not start a disruptive test merely to make the status green.
