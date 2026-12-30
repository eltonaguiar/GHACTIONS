# Badge / RED-row verification batch - 8 rows (2026-12-30)

- **Reviewed:** 2026-12-30 by hermes-deepseek-flash
- **Scope:** the 8 rows INDEX.json marked RED, re-verified from each workflow's OWN runs endpoint and its own run log.
- **Method:** run id resolved from `repos/<repo>/actions/workflows/<file>/runs?branch=main`; log read with `gh run view <id> --log`; every quoted line below was asserted programmatically as a verbatim substring of the raw runtime log (source-echo lines rejected).
- **Prior tick:** `statistical_validation` was re-verified RED on the previous tick (541 signals vs a 1000 threshold, failing daily since 2026-12-20).

| Workflow | Run | Badge | Verdict |
|---|---|---|---|
| alpha-engine-fast | [52831060726](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52831060726) | success | **GREEN_BUT_PARTIAL** |
| auto-shutdown-monitor | [52710363872](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52710363872) | success | **GREEN_VERIFIED** |
| backfill | [52835267254](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52835267254) | success | **GREEN_VERIFIED** |
| db-backup-email | [52680296062](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52680296062) | success | **GREEN_BUT_PARTIAL** |
| overnight-mutations | [51887016019](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/51887016019) | failure | **RED_VERIFIED** |
| secret-rotation-check | [52701613761](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52701613761) | failure | **RED_VERIFIED** |
| strategy-exploration | [52748779246](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52748779246) | success | **GREEN_VERIFIED** |

## alpha-engine-fast - GREEN_BUT_PARTIAL

- **Run:** [52831060726](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52831060726) (latest completed run from this workflow's OWN runs endpoint, conclusion `success`)

Runs the FAST alpha variant, commits data, pushes. The step `Run Alpha Engine FAST variant` is marked success while its own log carries `##[error]26 of 451 strategies failed` and a Binance outage in `gainer_promoter`. The badge is honest for execution and push, not for the 26 strategies.

```log
2026-12-30T20:39:30.9154160Z ##[error]26 of 451 strategies failed: contrarian_high_trust, ema21_retracement, ema50_retracement, ema_stack_retracement, fear_greed_extreme_dca, gainer_breakout_continuation, gainer_early_momentum_rider, gainer_momentum_portfolio, ichimoku, macd_divergence (+16 more) -- see per-strategy errors above
2026-12-30T20:39:30.9169957Z   [gainer_promoter][ERROR] All Binance endpoints failed for /api/v3/ticker/24hr
2026-12-30T20:45:14.4131068Z Push succeeded on attempt 1
```

**What the next run must show:** The strategies step must fail (or annotate the count) when strategies fail, or the row stays a caveated green.

## auto-shutdown-monitor - GREEN_VERIFIED

- **Run:** [52710363872](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52710363872) (latest completed run from this workflow's OWN runs endpoint, conclusion `success`)

Reads the bond_scanner pick/close history and decides whether to stop open picks. The monitor found nothing open, so there was nothing to stop. Prior two runs (52480157104, 52255538448) failed, so the row's RED was earned; this run is honest.

```log
2026-12-30T08:20:13.0952501Z   open picks: 0 - nothing left to stop
```

**What the next run must show:** The next scheduled run should keep printing the per-strategy `by strategy:` line and `open picks: N`.

## backfill - GREEN_VERIFIED

- **Run:** [52835267254](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52835267254) (latest completed run from this workflow's OWN runs endpoint, conclusion `success`)

Backfills tracking files and commits them. The commit step found no tracked change, so the push was a no-op by design.

```log
2026-12-30T20:39:19.4786998Z Nothing to push — local HEAD matches origin/main
```

**What the next run must show:** A run that actually writes rows, to show the backfill path itself.

## db-backup-email - GREEN_BUT_PARTIAL

- **Run:** [52680296062](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52680296062) (latest completed run from this workflow's OWN runs endpoint, conclusion `success`)

CORRECTION of batch 146 (`2026-12-30-tick-badge-batch-146-db-backup-email.md`, which said `Caveat: None material`). The 50webs dump/restore jobs are real, but the third job `Backup GoDaddy databases (gx10, static IP)` lost its connection on `ejaguiar1_stocks` and the step still concluded success: `EXPORTED 8/9 databases`, `NOT EXPORTED: ejaguiar1_stocks`, `##[warning]1 database(s) not dumped`. The stocks DB is covered from 50webs by the other two jobs, but the GoDaddy-side dump is silently missing.

```log
2026-12-30T04:39:28.2294993Z ##[error]InterfaceError: 2013: Lost connection to MySQL server during query
2026-12-30T04:39:28.2303838Z EXPORTED 8/9 databases
2026-12-30T04:39:28.2303965Z NOT EXPORTED: ejaguiar1_stocks
2026-12-30T04:39:28.2304347Z ##[warning]1 database(s) not dumped
```

**What the next run must show:** Either the GoDaddy dump step fails when any database is not dumped, or a later run shows 9/9.

## overnight-mutations - RED_VERIFIED

- **Run:** [51887016019](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/51887016019) (latest completed run from this workflow's OWN runs endpoint, conclusion `failure`)

Binance mirrors all returned HTTP 451 and the CoinGecko fallback returned HTTP 400, so zero symbols loaded and the mutator failed closed on purpose. Latest completed run is 2026-12-26; the row has not run since, so RED is current and the schedule may be stale.

```log
2026-12-26T03:55:22.6620058Z 03:55:22 [INFO] Data fetched: 0 symbols ready
2026-12-26T03:55:22.6620717Z 03:55:22 [ERROR] No symbol has the 2000-candle tier loaded. Refusing to evolve on empty data (fail closed).
```

**What the next run must show:** A run whose data fetch succeeds, or a documented decision to stop the mutation schedule.

## secret-rotation-check - RED_VERIFIED

- **Run:** [52701613761](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52701613761) (latest completed run from this workflow's OWN runs endpoint, conclusion `failure`)

The credential expiry check fails every day by design: `GH_PAT` is due 2027-01-04 (5 days left) and the `DB_PASS_*` set expired 2026-12-17 (-13 days). This is the real condition tracked by open issues #2892 and #2757, not a flake.

```log
2026-12-30T07:53:08.8966823Z ##[error]`GH_PAT` is due: expiry 2027-01-04, 5 day(s) left (owner eltonaguiar) - the dispatch dies silently (HTTP 401/403 on the POST). The sender's failing run now opens a [fast-path] issue in this repository, and the review repo's watchdog pages within an hour because the FTE registry moved and no dispatch-sourced sync followed.
2026-12-30T07:53:08.8978256Z ##[error]`DB_PASS_* (50webs MySQL: the ten ejaguiar1_* application accounts)` is expired: expiry 2026-12-17, -13 day(s) left (owner eltonaguiar) - whoever reads the public repository, the FTP-served web root or any of the ~27 tracked files naming these values can authenticate to the account and read/write its schema. The exposure does not decay: a value published for a year is as live as one published today until the account password changes.
```

**What the next run must show:** Rotation of GH_PAT and DB_PASS_*, then a green run.

## strategy-exploration - GREEN_VERIFIED

- **Run:** [52748779246](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52748779246) (latest completed run from this workflow's OWN runs endpoint, conclusion `success`)

Explores strategies, regenerates the hub and pushes index-only. The first push lost a race to main, backed off and retried; attempt 2 pushed. All gates (panel basis pins, freshness/anchor, run-level verdict) passed.

```log
2026-12-30T12:48:26.1084021Z Pushed 2d298602e on index-only attempt 2
```

**What the next run must show:** Nothing new; keep the same gates on the next run.
