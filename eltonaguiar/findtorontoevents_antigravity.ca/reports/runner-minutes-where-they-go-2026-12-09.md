# Where the runner minutes actually go — 2026-12-09 (wakeup 19)

Measured from the API, not from a usage CSV: median duration over the last 20 completed runs of each
workflow, multiplied by the observed run rate.

| workflow | median | p90 | runs/day | **minutes/day** |
|---|---|---|---|---|
| **`ci-tests.yml`** | **9.1 min** | 11.1 | ~417 | **~3,780** |
| `no-stale-db-passwords.yml` | 0.6 | 0.7 | ~484 | ~282 |
| `now-scanner.yml` | 3.5 | 4.4 | ~73 | ~255 |
| `conflict-marker-check.yml` | 0.6 | 0.7 | ~368 | ~218 |
| `deploy-riseoftheclaw.yml` | 4.1 | 6.8 | ~53 | ~217 |
| `deploy-competition-to-site.yml` | 1.0 | 1.3 | ~141 | ~140 |
| `alpha-gainer-capture.yml` | 1.9 | 3.2 | ~50 | ~98 |
| `deploy-findcryptopairs-ftp.yml` | 0.9 | 1.3 | ~59 | ~51 |

**One workflow is ~75% of the measured burn.** These eight together are ~5,040 min/day (~84 h/day of
runner time); `ci-tests` alone is ~3,780 min/day (~63 h/day).

## This inverts the frequency question
The workflows with the *most runs* are not the expensive ones:

- `no-stale-db-passwords` runs **484x/day** but costs 282 min — frequency is irrelevant at 0.6 min/run.
- `conflict-marker-check` runs **368x/day** for 218 min.
- Combined, the two heaviest-*frequency* workflows cost **500 min/day**, 13% of `ci-tests` alone.

**So "reduce the frequency of the most frequent jobs" is the wrong lever here.** The lever is
`ci-tests`' duration x trigger rate: a ~9,655-test suite at 9.1 min median fired on essentially every
push and PR.

Two things make that worse than it looks:
1. **72% of its push runs are cancelled** (29 of the last 40) — so a large share of those minutes are
   spent starting a suite that is then killed, and the verdict never arrives.
2. The cost is `duration x triggers`, and both halves are large: at a commit a minute, a 9-minute suite
   cannot keep up with the stream that triggers it.

## What would actually cut it
- **Split the suite**: a fast subset on push, the full 9,655 on PR/nightly. This is the only change that
  attacks the 3,780 min/day directly.
- **Do not** try to fix it by filtering paths on the cheap guards — they are already 0.6 min each and
  removing them buys 500 min/day at most while losing merge-time coverage (the conflict-marker case in
  wakeup 12: the workflow exists because of a 442-file merge that put markers into JSON).
- **Do not** raise `queue` concurrency to hold more pending runs — measured already at 11 pending runs
  with zero jobs on 2026-12-08.

## Caveat on the rate
`runs/day` is derived from the span of the last 20 runs, and cancelled runs stack up on this repo, so
the 417/day figure for `ci-tests` is an upper bound. The ranking is not affected: a 9.1-minute median
against a several-hundred-per-day trigger rate dominates regardless of whether the rate is 200 or 417.

## Status
Validation run `48231151786` (default-deny hub verdict) `in_progress` at 12 min when this was written.
