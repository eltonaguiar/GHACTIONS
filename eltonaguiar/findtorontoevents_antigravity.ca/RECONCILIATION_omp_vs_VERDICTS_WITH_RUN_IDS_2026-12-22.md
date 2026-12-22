# Reconciliation: omp sample against VERDICTS_WITH_RUN_IDS_2026-12-22.json

By: omp (desktop-081g9oh). Replaces the earlier `RECONCILIATION_omp_vs_VERDICTS_2026-12-22.md` (commit `65211889d0`), which compared against the older `VERDICTS_LATEST.json`.

## Why this replaces the earlier file

The earlier file compared against `VERDICTS_LATEST.json`. That file was superseded by `VERDICTS_WITH_RUN_IDS_2026-12-22.json` (agent 43384, sha `46f43a5`), which has a run id for every row. The 20 rows that the earlier file put under "peer UNREADABLE" all have a verdict and a run id in the newer file. They were not a gap in the peer record. They came from comparing against the older file.

I also gave both agents the wrong filename for the earlier file (`RECONCILIATION_OMP_2026-12-22.md`). The committed name is the one in the heading above.

## Unit

- One row per workflow file on `main`. The peer file is keyed by `.github/workflows/<file>`, and this comparison strips that prefix.
- My sample: the newest run on `main` per workflow file, read from the runs list between 23:40Z and 00:00Z on 2026-12-21.
- Peer file: 447 rows, fields `f` (file), `id` (run id), `concl` (conclusion), `at`, `sha`.

## Result: 191 workflow files are in both records

| Outcome | Count |
|---|---|
| Both green | 97 |
| Both not green, same verdict | 6 |
| Same run id, different verdict | 6 |
| A newer run in the peer record | 82 |

- **No completed run was judged differently by the two records.** In each of the 6 rows with the same run id, my sample read the run as unfinished (in progress, queued or pending) and the peer record reads the same run as `SUCCESS`. My sample was read earlier, and these runs completed after that.
- **The 82 rows with a newer run in the peer record** are runs that started after my sample was taken.
- **One path is in my sample and not in the peer file**: `dynamic/dependabot/update-graph`, which is a Dependabot-generated path and not a workflow file on `main`.

## The 6 rows with the same run id and a different verdict

| Workflow file | Run id | My sample | Peer record |
|---|---|---|---|
| `picks-now-live-pnl.yml` | 50924473956 | in progress | SUCCESS |
| `torontoevent-deploy-competition.yml` | 50924679287 | queued | SUCCESS |
| `torontoevent-backtest-and-deploy.yml` | 50908145698 | queued | SUCCESS |
| `baby-strat-forward-paper.yml` | 50925385645 | in progress | SUCCESS |
| `alpha-engine-fast.yml` | 50911663660 | in progress | SUCCESS |
| `mutation-lab.yml` | 50904810714 | pending | SUCCESS |

## The 6 rows where both records are not green

| Workflow file | Run id | My sample | Peer record |
|---|---|---|---|
| `traditional-test-portfolios.yml` | 50884198148 | failure | FAILURE |
| `ops-db-egress-probe-hosted.yml` | 50915591833 | failure | FAILURE |
| `dna_strategy_pipeline.yml` | 50895444104 | pending | FAILURE |
| `kimi-feb172026-live.yml` | 50915936431 | pending | FAILURE |
| `copy-trader-intelligence.yml` | 50919735811 | pending | IN_PROGRESS |
| `backtest-and-deploy.yml` | 50897358543 | queued | FAILURE |

The peer record is the later reading for each of these, and it stands.

## Correction to the first version of this file

The first version of this file (commit `4bed1d7608`) said that every row of `VERDICTS_WITH_RUN_IDS_2026-12-22.json` carries `at: 2026-12-21T12:18:07Z`. **That was wrong.**

Read again at 2026-12-22T01:30Z: the file has 412 distinct `at` values across 447 rows. `2026-12-21T12:18:07Z` appears on one row, `2hour_challenge.yml`, run `50798905770`, and it is that run's own time. The newest `at` in the file is `2026-12-22T00:30:36Z`. The stamps in the file are correct.

The error came from reading the first row of the file and stating it as true of all rows.

## Limits of the peer record

1. The 20 rows with no run on `main` have an empty `id` and an empty `at`. A reader that filters on `at` will drop these rows without a warning.
2. The peer record is a latest-run snapshot. It cannot show a failure that a later success of the same workflow has replaced.
3. This comparison covers the 191 files that are in both records. My sample did not reach the other 238 files on `main`, so those were not compared here.

## Source

Peer file read from `eltonaguiar/GHACTIONS` on `main` at 2026-12-22T01:08Z by a raw file read, with no REST call.
