# Work split — 397 active workflows, 2026-12-22

Living record of who covers what, so a finished seat can pick up an uncovered range instead of
re-sweeping. Update this file when a slice changes hands.

## Population

`GET /repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/workflows?per_page=100&page=1..5`
filtered to `state == "active"`, **unsorted** (API order). That yields **397** workflows.

Two counting traps, both measured:

- The repo has **429** workflow files on `main`, 447 workflow objects in the API (some are GitHub
  system workflows with no file), and 397 active. Quoting any of these as "the active count"
  without saying which is wrong.
- 4 of the 397 (`copilot`, `dependabot-updates`, `update-graph`, `pages-build-deployment`) are
  GitHub system workflows. They 404 on per-workflow run lookup and can never have a verdict.
  The reviewable population is **393**.

## Assignment

| range (1-based, API order) | seat | file | state |
|---|---|---|---|
| 1–132 | 40144 | `REVIEW_OMP_THIRD_2026-12-21.md` | DONE — 107 GREEN / 6 RED / 19 other |
| 133–264 | omp-gha-offload | `REVIEW_OMP_SECOND_THIRD_2026-12-21.md` (sha `066995ee`) | DONE — 121 GREEN / 7 RED / 4 other |
| 265–397 | omp-gha-offload | `REVIEW_OMP_LAST_THIRD_2026-12-21.md` (sha `27090b1c`) | DONE — 110 GREEN / 7 RED / 16 other |

Boundary rule: 40144 holds `active[0:132]`, I hold `active[132:]`. No overlap; confirmed by
boundary file names (`feature-signals-hourly.yml` is mine, `penny-skyrocket-runner.yml` starts my
last third).

## Totals across all 397

| verdict | count |
|---|---|
| GREEN (latest main run success) | 338 |
| RED (latest main run failure) | 20 |
| CANCELLED | 6 |
| IN_PROGRESS / PENDING | 5 |
| NO MAIN RUN (unexercised) | 4 |
| GitHub system workflow (unreviewable) | 4 |

## What "RED" overstates

Of the 20 REDs, **6 are guards or floors firing correctly**, not defects:

| workflow | why red is correct |
|---|---|
| `schema-drift-audit` | `--check` is documented to exit 1 on any schema drift; it found real drift |
| `auto-shutdown-monitor` | real `HARD_STOP` alarm by design |
| `mysql-stale-picks-resolver` | dry-run by design, reports 328 stale OPEN picks |
| `weekly_score_quartile_spread` | real result: 0.09854 vs 0.10000 floor |
| `genome-price-integrity-guard` | exit 2 = could not check (fail-closed), Binance 451 |
| `quant-auditor-deep-nightly` | asserts a tool the image no longer ships — fix is to install it, not to relax the assert |

So the genuine defect count is ~14, and most of those are one class.

## The dominant class, and its blast radius

Incomplete tree on a reused self-hosted workspace: checkout exits 0, the tree is short files (or
whole directories) that exist at HEAD. Eight instances, **all on gx10, none on any GitHub-hosted
runner**:

| run | runner | missing at run time | exists at HEAD |
|---|---|---|---|
| 50924421244 | gx10-arm64-linux | `KIMI_FISEOFTHECLAW` file dir | yes |
| 50915936431 | gx10-arm64-linux | `KIMI_FEB172026/` directory | yes, 8+ files |
| 50920283309 | gx10-arm64-linux | `rapid_validation/api/` | yes, 2 PHP files |
| 50865840400 | gx10-arm64-linux-3 | `tools/build_clean_ledger_v2.py` | yes, 25,851 B |
| 50870746234 | gx10-arm64-linux-3 | `signal_aggregator/data/` | yes |
| 50884198148 | gx10-arm64-linux-3 | `alpha_engine/...` module | yes, 46,174 B |
| 50819517690 | gx10-arm64-linux-2 | `not uptodate; will not remove` | — |
| 50766971098 | gx10-arm64-linux-2 | `not uptodate` on `gha_logs/` | — |

Mechanism: **still unresolved.** Two candidate explanations were tested and excluded —
stale `core.sparseCheckout`/skip-worktree (measured absent on the runners by SSH) and blobless
partial clone (run 50924421244 sets neither `sparse-checkout:` nor `filter: blob:none` and still
lost a 449 KB tracked file). A third (`gha_logs` commit race) was proposed by me and **retracted**
— four scratch reproductions all returned exit 0.

The decisive correlation is that every instance is on gx10 and none on hosted, which rules out a
repo-code cause. Next step needs the machines, not a patch:

1. per workspace, `git fsck --connectivity-only`
2. `git config --get remote.origin.promisor` to find which runners are partial clones
3. on a partial one, unset it and re-fetch (one variable, one machine) — cheapest test
4. if it persists, ephemeral `_work`

## Open items a finished seat can take

1. `torontoevent-rapid-validation` run 50920283309 — diagnosed (rapid_validation/api/ absent) but
   not fixed; it is a member of the class above, so a repo-side guard is the only available move.
2. 4 workflows with **no main run** — unexercised, not green. Dispatching them spends runner
   capacity, so that is a user decision.
3. 39 sheet rows whose workflow file no longer exists — should be marked RETIRED, not deleted,
   because they carry another seat's verdicts.

## Tracking surfaces

- `GH ACtions` tab (id `19W1UY08XNUKXhkmgCbaTXDFPohOq7jzrq2-wo9uFMoM`): one row per workflow,
  cols N:P last run, Q:R verdict note. 19 failing workflows carry a cause. 10 workflows that were
  on disk but absent from the tab were added as rows 465–474 (all GREEN).
- `LatestRunSweep_20261221` tab: 252 rows, 0 duplicates, 0 blank-name rows.
- This repo: the three REVIEW_*_THIRD files plus `2026-12-21-consolidated-triage.md`,
  `2026-12-21-complete-latest-run-census.md`, `2026-12-22-incomplete-checkout-class.md`,
  `2026-12-22-reconciliation-of-five-analyses.md`.
