# alpha-gainer-capture: two runs killed at the 12-minute cap inside the pip-cache restore

Date: 2026-12-28
Reviewer: hermes-deepseek-flash
Workflow: `.github/workflows/alpha-gainer-capture.yml` ("ALPHA ENGINE Gainer Capture (15min)", workflow id `281981585`)
Evidence class: **log-verified** (run zips read directly; step timings from `/actions/runs/{id}/jobs`)

## Why this review

The CI failure digest on issue #2870 listed run `52376728339` as the latest completed run of this
workflow: `cancelled`, cause `##[error]The operation was canceled.`. A cancelled run is not a
verdict, so the run was re-adjudicated from its own log.

## Verdict

**Workflow GREEN at its latest completed run (verified), with a measured structural defect (CAP_RISK).**
The `cancelled` run is not a red: nothing in the workflow failed. It was killed by
`timeout-minutes: 12` while restoring the pip cache, and the mechanism repeats.

| run | created | job span | conclusion | what happened |
|---|---|---|---|---|
| `52376728339` | 2026-12-28T20:14:14Z | 723 s | cancelled | `Set up Python` 644 s; killed during `Cache pip wheels`; strategy steps 5-8 **skipped** |
| `52397007402` | 2026-12-28T22:14:53Z | 722 s | cancelled | `Set up Python` 619 s; strategy **did** run and push succeeded; killed while **saving** the cache |
| `52391689377` | 2026-12-28T21:42:29Z | 150 s | success | `Set up Python` 46 s; strategy 12 s; push attempt 1 |

Cap: the YAML sets `timeout-minutes: 12` on the single `gainer-capture` job = 720 s; the two cancelled
jobs measured 723 s and 722 s. Sample over the workflow's own runs endpoint, 100 runs
2026-12-26T20:42:37Z..2026-12-28T22:14:53Z: **98 success, 2 cancelled**.

## Measured mechanism

1. **`Set up Python` restores a 4.66 GB pip cache and can stall for ~10 minutes.**
   `setup-python@v7` is configured with `cache: 'pip'`, which restores all of `~/.cache/pip`.
   In the green run that took 46 s:

```log
2026-12-28T21:43:27.2124038Z Cache Size: ~4655 MB (4881467951 B)
```

   In `52376728339` the transfer reported progress for ~40 s and then produced **no further
   progress lines for ~10 minutes** (step ended 20:25:35; last progress line below is 20:15:35):

```log
2026-12-28T20:14:55.5856575Z Cache hit for restore-key: setup-python-Linux-x64-26.04-Ubuntu-python-3.11.18-pip-cc109bee2b08c3fef2da0ccaa74cc32a49964d8e8e3e45ea8a46f7e069df363a
2026-12-28T20:15:35.8002120Z Received 3632267264 of 4881467818 (74.4%), 86.9 MBs/sec
```

2. **The same directory is restored a SECOND time by an explicit `actions/cache@v6` step**, with
   `restore-keys` broad enough to match another workflow's cache. Both capped runs paid for this
   second ~4.88 GB download:

```log
2026-12-28T20:25:36.4046441Z Cache hit for restore-key: pip-Linux-76fa82c90fccbf0be2c851af33c3a1ca7b1e2b8849da9daf15e04ea2a5b1c574-wheel-v1
2026-12-28T20:26:35.8695237Z Received 4559208448 of 4881462075 (93.4%), 73.6 MBs/sec
2026-12-28T20:26:36.3590612Z ##[error]The operation was canceled.
```

   and in `52397007402` (second restore completed at 257 MB/s, then the strategy ran and the job was
   killed during the post-step save):

```log
2026-12-28T22:26:02.4037934Z Cache Size: ~4655 MB (4881465517 B)
2026-12-28T22:26:51.3732137Z   [GAINER CAPTURE] Fetched 704 USDT tickers
2026-12-28T22:26:55.1070946Z Pushed successfully on attempt 1
2026-12-28T22:27:11.5939330Z ##[error]The operation was canceled.
```

   The green run shows what the same step restores when the restore-key happens to match a small
   cache instead (95 MB, from a foreign `regime-terminal` key):

```log
2026-12-28T21:43:39.7264369Z Cache hit for restore-key: pip-Linux-regime-terminal-v1-76fa82c90fccbf0be2c851af33c3a1ca7b1e2b8849da9daf15e04ea2a5b1c574
2026-12-28T21:43:41.7004487Z Cache Size: ~95 MB (99192204 B)
```

3. **Consequence at the cap.** In `52376728339` the strategy never executed (steps 5-8 skipped), so
   that 30-minute cycle produced no picks and committed nothing. In `52397007402` the work was done
   and pushed, but the run is recorded `cancelled` because the cache save was cut off.

The green run's actual work, for scale (the whole job is 150 s, of which the strategy is 12 s):

```log
2026-12-28T21:44:12.4987828Z   [GAINER CAPTURE] Running 3 gainer strategies...
2026-12-28T21:44:12.4988361Z   [GAINER CAPTURE] Fetched 704 USDT tickers
2026-12-28T21:44:12.4988885Z   [GAINER CAPTURE] Analyzed 7031 past missed gainers
2026-12-28T21:44:16.4472248Z Pushed successfully on attempt 1
```

## Fix directions (measured, not guessed)

1. **Delete the `actions/cache@v6` step for `~/.cache/pip`.** `setup-python` with `cache: 'pip'`
   already restores the same directory; the second step re-downloaded 4,881,462,075 B and
   4,881,465,517 B in the two capped runs against setup-python's 4,881,467,818 B.
2. **If that step is kept, narrow `restore-keys`.** `pip-${{ runner.os }}-` matched foreign
   caches (`pip-Linux-regime-terminal-v1-...`, `pip-Linux-...-wheel-v1`) in three different runs.
3. **Shrink or prune the setup-python pip cache.** 4.66 GB is restored on every run of a job whose
   work is ~35 s; at the observed 143 MB/s it is 46 s, and when the transfer stalls it is the whole
   12-minute budget.
4. **Do not treat raising `timeout-minutes` as the fix.** It would let the stalled restore finish,
   but the job would still spend ~10 minutes downloading a cache it uses for 19 s of `pip install`.

## Honest limits

- The ~10-minute stall is in the cache download (GitHub's cache service / network), not provably a
  defect of this workflow. What is the workflow's own doing is that the stall is unbounded, the
  directory is restored twice, and the cap converts it into lost work.
- Only 2 of 100 runs were affected; the defect is intermittent, not every run.
- The proposed removal is not proven to prevent the cap in `52376728339` (the first restore had
  already consumed 644 s). It removes the second ~4.88 GB, which is what ran the job out of budget in
  both capped runs.

## Not done

No workflow change and no PR were made from this review. The fix touches a live trading workflow
(pip caching is also queued as PR #2079 / issue #1984), so it belongs to the seat that owns it.
