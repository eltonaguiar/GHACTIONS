# Tick T383 - badge batch 78

Run time: 2026-12-27 15:37 EST (2026-12-27 20:37Z)
Scope: 8 workflow rows, alphabetical continuation after `panel-filename-guard` (batch 77).
Verdicts: 5 GREEN_VERIFIED, 2 GREEN_NOOP, 1 BY_DESIGN (dark row).
Method: live `state`/`path` per workflow from `GET /repos/.../actions/workflows/<id>`; run id resolved from each workflow's own `/actions/workflows/<id>/runs?branch=main`; every log read with `gh api repos/.../actions/runs/<id>/logs` and unzipped; only timestamped runtime lines quoted (echoed `run:` blocks rejected).

| workflow | run id | state | verdict |
|---|---|---|---|
| paper-pilot-daily | 52116525859 | active | GREEN_NOOP |
| parquet-ingest | 49543520030 | active (YAML absent on main) | BY_DESIGN (dark row) |
| pead-shadow-collector | 51855913120 | active | GREEN_VERIFIED |
| peer-claim-verification | 50744817252 | active | GREEN_VERIFIED |
| penny-skyrocket-runner | 51800879059 | active | GREEN_VERIFIED |
| penny-stock-picks | 51783889451 | active | GREEN_NOOP |
| php52-compat-lint | 51735578547 | active | GREEN_VERIFIED |
| php52-gate | 45917775056 | active | GREEN_VERIFIED |

## paper-pilot-daily - 52116525859 - GREEN_NOOP
- Latest run 2026-12-27T13:35Z, schedule, conclusion success. It does no work:
  - `2026-12-27T13:36:43.4455479Z ##[warning]strategy build artifacts not staged under tools/strategy_builds_2026-05-31 - running with whatever exists at /tmp/strategy_builds_2026-05-31`
  - `2026-12-27T13:36:43.4724543Z python: can't open file '/tmp/strategy_builds_2026-05-31/master_paper_pilot_harness.py': [Errno 2] No such file or directory`
  - `2026-12-27T13:36:43.4747532Z ##[warning]harness returned non-zero - see status JSON`
  - `2026-12-27T13:36:43.4960683Z ##[warning]no status file at reports/peer_claude-master_paper_pilot_status_2026-12-27.json`
- Structural, not transient: `git ls-tree -r FETCH_HEAD | grep strategy_builds_2026-05-31` on main@016add98 returns nothing - the harness and its build dir are not in the repo at all. The workflow's own header says it "emits reports/peer_claude-master_paper_pilot_status_<date>.json, and commits the status JSON back to main", so it has never produced its advertised output on this runner. The green badge is only the `|| echo` warning masks.

## parquet-ingest - 49543520030 - BY_DESIGN (dark row)
- Registered `281986095 active .github/workflows/parquet-ingest.yml`, but `git show FETCH_HEAD:.github/workflows/parquet-ingest.yml` on main: `fatal: path ... does not exist in 'FETCH_HEAD'`. With no YAML on the default branch it can never be scheduled again.
- Last run 2026-12-15T12:47Z (success) did real work before the file disappeared: `2026-12-15T12:49:10.2207098Z 2026-12-15 12:49:10,220 INFO Ingestion complete: 15000 new bars across 15 pairs x 2 intervals` and `2026-12-15T12:49:10.2207786Z Total new bars ingested: 15000`.

## pead-shadow-collector - 51855913120 - GREEN_VERIFIED
- Latest run 2026-12-25T22:14Z, success. Real work with values:
  - `2026-12-25T22:33:00.6222186Z {"ok": true, "ticker_count": 498, "completed": 498, "missing": 0, ...}` (earnings calendar refreshed)
  - `2026-12-25T22:33:01.1033186Z [pead_shadow_runner] 2026-12-25T22:33:01.103070+00:00 - 0 PEAD shadow signal(s)`
  - `2026-12-25T22:33:01.1033737Z [pead_shadow_runner] no new signals; log unchanged`
- 0 signals is a quiet slate, not a failure: the runner printed its own summary line. Note the step is `|| echo "::warning::..."` (fail-open), so a future crash would still show green - not observed here.

## peer-claim-verification - 50744817252 - GREEN_VERIFIED
- Weekly, latest run 2026-12-21T06:40Z, success. The verifier ran against origin/main and printed per-claim adjudications, e.g.
  - `2026-12-21T06:42:38.3399225Z [A1i] NOT LANDED (manual judgement required)  (hand: VERIFIED)  <-- DISAGREE  [manual]  [supporting=0 refuting=2]`
  - `2026-12-21T06:42:38.3443048Z [B5] VERIFIED  (hand: VERIFIED)  [supporting=3 refuting=0]`
  - `2026-12-21T06:42:38.3397698Z [verify_peer_claims] WARNING: working tree has uncommitted changes; every check reads origin/main, never the working copy`
- Real side effects: `reports/peer_claim_verification_latest.json` + `updates/peer-claim-verification-latest.md` written. Earlier failure 49230593954 (2026-12-14, schedule) predates the 2026-12-21 success; the dispatch 49244460867 on 2026-12-14 was the interim fix path.

## penny-skyrocket-runner - 51800879059 - GREEN_VERIFIED
- Latest run 2026-12-25T14:37Z, success. Real scan with counts:
  - `2026-12-25 14:38:49,508 [INFO] skyrocket_detector: Scanning 69 symbols for skyrocket setups...`
  - `2026-12-25 14:39:00,011 [INFO] skyrocket_detector: Fetched data for 41 / 59 symbols`
  - `2026-12-25 14:39:00,080 [INFO] skyrocket_detector: Scan complete: 0 picks from 41 symbols`
  - `2026-12-25 14:39:00,080 [INFO] skyrocket_detector: Saved 0 picks to .../alpha_engine/data/skyrocket_picks.json`
- 0 picks is a legitimate empty result (18 symbols had no data / delisted, e.g. `$NVRS: No data found, symbol may be delisted`). The step is fail-open (`|| echo "Penny skyrocket scan failed ..."`), so a crash would also be green - not observed here.

## penny-stock-picks - 51783889451 - GREEN_NOOP
- Latest run 2026-12-25T12:18Z, success, but the tracking step did nothing because the API returned a non-JSON body:
  - `2026-12-25T12:25:42.6235183Z picks: non-JSON response (335 bytes) - skipping`
  - `2026-12-25T12:25:42.6235838Z No active picks to track`
- The workflow is designed to exit 0 on a transient API problem, so the green badge says nothing about whether picks were tracked. The 335-byte non-JSON body from `https://findtorontoevents.ca/findstocks/portfolio2/api/penny_stock_picks.php?action=picks` is the actual signal: the endpoint answered with something that is not JSON that day.

## php52-compat-lint - 51735578547 - GREEN_VERIFIED
- Latest run 2026-12-25T05:56Z, success (push event). Real lint plus tests:
  - `2026-12-25T05:57:22.4469360Z php52 lint: skipped 5 file(s) that are stubbed on the 5.2 host: live-monitor/api/db_audit.php, ...`
  - `2026-12-25T05:57:22.4801278Z php52 lint: 150 file(s) scanned, 0 new finding(s), 0 baselined`
  - `2026-12-25T05:57:29.0567204Z 18 passed in 0.96s`

## php52-gate - 45917775056 - GREEN_VERIFIED
- Latest run 2026-11-27T00:37Z, success (push event; no schedule, so no newer run is expected until a relevant push).
  - `2026-11-27T00:37:38.4889505Z Validating investments/ against the production PHP 5.2.17 constraints`
  - `2026-11-27T00:37:38.5186460Z PHP 5.2 validation passed: 7 file(s)`
  - `2026-11-27T00:37:39.3503103Z 7 passed in 0.53s`
- Its runs are a month old only because it is push-triggered; the badge is not stale evidence of failure.

## Not done
- No PR, no merge, no issue opened for the paper-pilot no-op or the penny-picks non-JSON response (both recorded here as verdicts only).
- No `meta.json` verdict promotion; no workflow change.
- Open queue refreshed this tick: 0 PRs, 2 issues - #2854 (auto-shutdown HARD_STOP, commented 2026-12-27 15:06 EST by the previous tick) and #2757 (owner credential rotation, secrets - not touched per directive).
- Next tick continues after `php52-gate` alphabetically.
