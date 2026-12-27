# Fleet review 2026-12-27 (cron)

Scope: eltonaguiar/findtorontoevents_antigravity.ca + corpus eltonaguiar/GHACTIONS.
Read at 2026-12-27 01:03-01:40 EST (06:03-06:40Z). Corpus figures are from
`eltonaguiar/findtorontoevents_antigravity.ca/INDEX.json` on GHACTIONS `main`
(the index the gates read), not the differently-scoped repo-root copy.

## Corpus state (INDEX.json @ GHACTIONS main)

466 workflows: 377 GREEN_VERIFIED, 64 BY_DESIGN, 15 SILENT_FAILURE, 6 RED,
2 COST_DEFECT, 2 PROVISIONAL_GREEN.

Review layer (`tools/count_reviews.py`): 461 review documents, 272 meet the
evidence rubric, 18 slugs without a review.

Main repo: 0 open PRs, 3 open issues (#2795 CI failure digest, #2757
credential rotation, #2741 torontoevent.net unreachable). Last 400 runs on
main: a single failure (update-creator-news).

## RED rows re-derived against their own acceptance test

Each was re-run from `meta.json.verdict_note`; none is promotable.

| workflow | newest run | acceptance test | result |
|---|---|---|---|
| alpha-engine-fast | 52055343470 (success, 12-27 04:14Z) | no `N of M strategies failed` line | STILL RED: `##[error]25 of 451 strategies failed` at 04:34:10Z |
| backfill | 52057749225 (success, 12-27 04:37Z) | inventory query finishes without MySQL 2013 | STILL RED: `inventory query did not finish: OperationalError: (2013, 'Lost connection ...')` |
| auto-shutdown-monitor | 51920456018 (failure, 12-26 08:15Z) | no HARD_STOP | STILL RED: `Problems: 20  Retired: 19`; HARD_STOP on alpha_engine, QuanEngine, bond_scanner (path_sigma>3.0, -50% notional loss); drawdown fixed, other reasons remain |
| statistical_validation | 52033214750 (failure, 12-27 00:43Z) | validator passes | STILL RED, NEW CLASS: `only 502 signals, need 1000` - `closed_picks.json` now yields 502 closed trades, was 2244 on 12-22. Input data shrank; not the earlier `1/4 checks` true-negative |
| strategy-exploration | 52032346754 (failure, 12-27 00:35Z) | DRIFT canary reconciles AND no panel-freshness regression | STILL RED: `CANARY FAILED: 38 DRIFT + 0 NO_LEDGER`; `FAIL: 3 latest-exit regression(s) across 3 row(s) [FX-02, FX-09, FX-10]`; run-level `##[error]regen moved a row's latest exit backwards` |
| db-backup-email | 52057693852 in progress | GoDaddy leg connects | CHANGED: the "Backup GoDaddy databases (gx10, static IP)" job SUCCEEDED 12-27 04:39Z after 4 failures; the 50webs stocks leg is still running (started 05:52Z). Host reachability appears recovered on this route |

## Notable SILENT_FAILURE re-checks

- **dna_strategy_pipeline** - reproduced from its own commit ea12d9080
  (12-27 04:34Z, "Update active picks"): `picks: []` with
  `metadata.total_picks: 3`. The empty writer still clobbers the shared
  `genome/active_picks.json`.
- **paper-pilot-daily** - reproduced: harness path
  `/tmp/strategy_builds_2026-05-31/master_paper_pilot_harness.py` does not
  exist, step masked with `|| echo`, artifact upload empty.
- **update-creator-news** - no longer silent, it fails loudly:
  `curl exit 28` x3 then `##[error]server unreachable after 3 attempts`.
  The endpoint `https://findtorontoevents.ca/fc/api/aggregate_creator_news.php`
  times out from here (30 s, HTTP 000) while the site root and
  torontoevent.net answer 301 in <0.3 s - the PHP endpoint hangs, the host
  is up. Two consecutive schedule failures (02:36Z, 04:36Z).

## Changes made this tick

Corpus validator was red for 5+ consecutive runs (since 12-27 04:37Z at least)
at the verdict-parity gate: `deploy-riseoftheclaw` page said RED while
INDEX said GREEN_VERIFIED (its last five main runs are success), and
`smart-money-tracker` page said GREEN_VERIFIED while INDEX said
PROVISIONAL_GREEN.

- 3bc84d352 - `data/workflows.json` regenerated with
  `tools/refresh_page_data.py --write` (42 differences, 466 rows). `--check`
  and `check_verdict_consistency.py` exit 0; state parity OK.
- 452b1b443 - `readme.txt` coverage line baked from INDEX
  (`tools/bake_readme.py --bake`): the entry-point gate was red on
  `7 RED, 1 PROVISIONAL_GREEN` vs INDEX `6 RED, 2 PROVISIONAL_GREEN`. That
  staleness predates this tick; the parity gate had been failing first and
  hid it.
- Corpus validator on 452b1b443: **success** (`failed: []`).

## Items needing owner attention

1. `dna_strategy_pipeline` - two writers on `genome/active_picks.json`; the
   empty writer must skip. Still clobbering as of 04:34Z.
2. `statistical_validation` - `closed_picks.json` shrank 2244 -> 502 closed
   trades; either data loss or a changed read path. Decide before relaxing
   `--min-signals` (lowering it would hide the shrink).
3. `strategy-exploration` - 38 DRIFT canary plus panel-freshness regression
   on FX-02/FX-09/FX-10; the hub is deliberately not published on these runs.
4. `auto-shutdown-monitor` - path_sigma>3.0 and a -50% notional loss now
   carry the HARD_STOPs; drawdown reason is gone.
5. `update-creator-news` - hanging PHP endpoint `aggregate_creator_news.php`
   (host up). Needs a server-side timeout/fix, not a workflow retry bump.
6. `db-backup-email` - GoDaddy leg succeeded today; confirm before closing,
   and the silent-partial-backup guard (only `total==0` fails) is still
   unaddressed.
7. `backfill` - MySQL 2013 inventory timeout persists on every green run.
8. `alpha-engine-fast` - 25/451 strategies fail inside a green run;
   badge monitoring cannot see it.
