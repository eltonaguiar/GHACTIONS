# Badge-only greens, batch G — adjudicated from the run logs (2026-12-11 05:00 EST)

Eight scheduled workflows the fleet snapshot carries as GREEN with no log evidence. Each row was
adjudicated by resolving the run id from that workflow's OWN `actions/workflows/<file>/runs` endpoint
(`branch=main`), then reading `gh run view --log` and quoting a timestamped runtime line. Source echoed
into the log (`print(`, `def `, `f"`, leading `#`, `sys.exit(`) was rejected, not quoted.

| workflow | run id | event | VERIFIED verdict | deciding runtime line |
|---|---|---|---|---|
| `alpha-verify-predictions` | 48744147486 | schedule | GREEN_VERIFIED | `[VERIFY] Checked 3, updated 3, skipped 0` / `[VERIFY] Accuracy: 50.0%` / `[VERIFY] Written to .../alpha_engine/data/prediction_verification_log.json` |
| `alpha-weekly-validation` | 47766413831 | schedule (weekly) | GREEN_VERIFIED | `Total windows         : 1` / `Verdict               : UNSTABLE: < 60% of windows pass -- performance is not consistent` / `Pushed successfully on attempt 1` |
| `analyst-tracker` | 48746310095 | schedule | **SILENT_FAILURE** | `JSON exports updated` then `Nothing to push — local HEAD matches origin/main` — while the committed `predictions/data/analyst_leaderboard.json` is still the `2026-03-26T16:14:40` stub (`"leaderboard": [], "total_analysts": 0`) |
| `anti-overfit-gate` | 48723187869 | schedule | BY_DESIGN (report-only) | `21 passed, 1 skipped in 0.59s` / `RESULT: FAIL` / `##[warning]gate failed (pre-existing null cohort); NOT blocking this run` |
| `asset-class-freshness-watchdog` | 48556044778 | schedule | GREEN_VERIFIED | `Wrote: /tmp/asset_class_freshness.json` / `Artifact asset-class-freshness-report has been successfully uploaded! Final size is 1569 bytes` |
| `asterdex-paper-trading` | 48753384776 | schedule | **SILENT_FAILURE → FIXED** | `[ERROR] Klines fetch failed for BTCUSDT: HTTP Error 451:` ×10 symbols, then `Found 0 signals:` and exit 0. Fixed in PR #2117, verified on main-dispatched run 48758001168 |
| `audit-drift-telemetry` | 48732255278 | schedule | GREEN_VERIFIED | `[data-source-health] binance_primary: OK 436ms HTTP 200` / `[data-source-health] coingecko: OK 150ms HTTP 200` / `Artifact audit-drift-telemetry ... 4478 bytes` |
| `audit-frontend-manifest` | 48738350764 | schedule | GREEN_VERIFIED | `buttons=46  tabs=17  filters=28  guide_concepts=10` / `No changes to commit — manifest already up to date.` |

## 1. `alpha-verify-predictions` — GREEN_VERIFIED

Run 48744147486, event `schedule`, 2026-12-11T08:21:49Z:

```
[VERIFY] Checked 3, updated 3, skipped 0
[VERIFY] Summary: 1 correct, 1 wrong, 3 neutral, 0 pending
[VERIFY] Accuracy: 50.0%
[VERIFY] Written to /home/runner/work/.../alpha_engine/data/prediction_verification_log.json
```

Real work: 3 predictions resolved and the verification log rewritten. Scope note only — 3 per tick,
so a 500-prediction backlog resolves at ~3/hour; that is a throughput observation, not a defect.

## 2. `alpha-weekly-validation` — GREEN_VERIFIED

Run 47766413831, weekly, 2026-12-07T06:46:16Z:

```
Total windows         : 1
Weak windows          : 1
Verdict               : UNSTABLE: < 60% of windows pass -- performance is not consistent
WR  (mean +/- std)    : 0.4157 +/- 0.0000
2026-11-11 to 2026-12-11: WR=41.6%, PF=0.58, n=498
...
3 files changed, 50 insertions(+), 242 deletions(-)
Pushed successfully on attempt 1
```

Publishing an UNSTABLE verdict *is* the job working. The window count is 1, so the verdict carries
exactly one sample — the gate has no multi-window evidence yet.

## 3. `analyst-tracker` — SILENT_FAILURE (measured)

Run 48746310095, `schedule` (the hourly `28 * * * *` validate job), 2026-12-11T08:36:12Z:

```
cd predictions && python validation/price_validator.py
No active predictions to validate.
...
JSON exports updated
git add predictions/data/*.json predictions/data/*.csv 2>/dev/null || true
git reset predictions/data/*.db predictions/data/*.db-journal 2>/dev/null || true
M	predictions/data/analyst_active_calls.json
M	predictions/data/analyst_leaderboard.json
M	predictions/data/leaderboard.json
Nothing to push — local HEAD matches origin/main
```

Two independent defects, both silent:

1. **The state database is never persisted.** `predictions/db.py` opens a sqlite file at
   `predictions/data/predictions.db`, and the commit step's `git reset predictions/data/*.db`
   deliberately drops it. Every job therefore starts on a fresh checkout with an **empty** database:
   the validator finds nothing (`No active predictions to validate.`) and the exports are empty.
   Evidence that this has been true for months: the committed
   `predictions/data/analyst_leaderboard.json` is still
   `{"updated_at": "2026-03-26T16:14:40.024198+00:00", "leaderboard": [], "total_analysts": 0}` —
   a 124-byte stub from 2026-03-26 — and `analyst_active_calls.json` is a 97-byte
   `{"active_calls": [], "total_active": 0}` stub from the same minute.
2. **The `git add` glob aborts.** `predictions/data/` contains no `.csv` file at all, and `git add`
   fails the whole invocation when one pathspec matches nothing (`fatal: pathspec 'predictions/data/*.csv'
   did not match any files`); `2>/dev/null || true` hides it. So even the *scraper* job's JSON output —
   the one job that populates the DB it just built — is thrown away. The `M` lines above are exactly
   the files that were meant to be staged.

Net: the workflow has been green for nine months while publishing empty leaderboards. Fix requires a
persistence decision (commit the sqlite file, cache it, or move to MySQL) plus splitting the `git add`
pathspecs — filed as an issue rather than patched blind.

## 4. `anti-overfit-gate` — BY_DESIGN (report-only on schedule)

Run 48723187869, `schedule`, 2026-12-11T05:46:25Z:

```
21 passed, 1 skipped in 0.59s
ledger: 21.7 MB, generated_at=2026-12-11T05:00:40.696427+00:00, top-level picks=5
DSR >= 0.95   PBO < 0.5   n >= 100
[FAIL] kimi_riseoftheclaw  (n=1776)
DSR=2.219173833394217e-09  PBO=0.5  SR/period=-0.07539734824696877
- PBO 0.5000 >= 0.5 (backtest overfit)
[FAIL] battleground  (n=209)
DSR=0.2703970457265143  PBO=0.6071428571428571  SR/period=0.13804426666573766
- PBO 0.6071 >= 0.5 (backtest overfit)
[FAIL] crypto_signal_engine  (n=73)
- n=73 < 100 closed picks: sample too small to clear the DSR/PBO gates
RESULT: FAIL
##[warning]gate failed (pre-existing null cohort); NOT blocking this run -- see tools/anti_overfit_gate.py output
```

First read of this run says "the gate fails everything and the job is green anyway" — that reading is
wrong, and the workflow file says why. `anti-overfit-gate.yml` has **two** gate steps: a blocking one
gated `if: github.event.inputs.blocking == '1'` (the explicit promotion path) and a report-only one for
`schedule`/`pull_request` that runs `--allow-empty` and converts the non-zero exit into a **named**
`::warning` — the log carries exactly that warning above. So the green badge is the designed behaviour
for a scheduled report; the gate does block when a promotion asks it to. Nothing to fix. The honest
finding is the state of the cohort: every strategy fails DSR/PBO, `kimi_riseoftheclaw` at DSR 2.2e-09,
`battleground` at PBO 0.6071, `crypto_signal_engine` under the 100-pick floor.

## 5. `asset-class-freshness-watchdog` — GREEN_VERIFIED

Run 48556044778, `schedule`, 2026-12-10T13:25:09Z:

```
Wrote: /tmp/asset_class_freshness.json
Wrote: /tmp/asset_class_freshness.md
Artifact asset-class-freshness-report has been successfully uploaded! Final size is 1569 bytes. Artifact ID is 16409503625
```

Runs `--warn-only` against `dashboard_data.json` (20,413,217 B read in this run) and publishes a report
artifact. Green and honest; it warns, it does not gate.

## 6. `asterdex-paper-trading` — SILENT_FAILURE, fixed and verified (PR #2117)

Before — run 48753384776, `schedule`, 2026-12-11T09:21:57Z, conclusion `success`:

```
[ERROR] Klines fetch failed for BTCUSDT: HTTP Error 451:
[ERROR] Klines fetch failed for ETHUSDT: HTTP Error 451:
[ERROR] Klines fetch failed for SOLUSDT: HTTP Error 451:
[ERROR] Klines fetch failed for APTUSDT: HTTP Error 451:
[ERROR] Klines fetch failed for TIAUSDT: HTTP Error 451:
[ERROR] Klines fetch failed for DOTUSDT: HTTP Error 451:
[ERROR] Klines fetch failed for ADAUSDT: HTTP Error 451:
[ERROR] Klines fetch failed for AVAXUSDT: HTTP Error 451:
[ERROR] Klines fetch failed for XLMUSDT: HTTP Error 451:
[ERROR] Klines fetch failed for ALGOUSDT: HTTP Error 451:
Found 0 signals:
Trades:      12 (6W / 6L)
No changes to commit
Deployed to: https://findtorontoevents.ca/findstocks/trading/
```

`api.binance.com` answers **HTTP 451** to GitHub-hosted runners (US egress). 10/10 symbols failed on
every run, the portfolio sat frozen at $999.45 / 12 trades, and the badge stayed green. Two further
silent holes on the same path: the scanner step piped into `tee` (exit status was tee's, not python's),
and the commit step's `git add` passed an unmatched/ignored pathspec so the tracked
`dashboard_data.json` was never staged (`No changes to commit` every hour).

After — PR #2117, squash-merged as `5f009191` on main. Verified twice: workflow_dispatch on the
PR branch (run 48755449339, exact content of the merge) and then on **main** itself (run 48758001168,
`trade` job `success`). Branch-run log:

```
[Klines] 10/10 symbols fetched via https://data-api.binance.vision
Found 0 signals:
Dashboard data: 0 open, 12 closed, balance=$999.45
1 file changed, 1 insertion(+), 1 deletion(-)
=== Push attempt 1/8 (budget 270s) ===
Pushed successfully on attempt 1
Deployed to: https://findtorontoevents.ca/findstocks/trading/
```

The main-run log (job 149890329561, `trade`, 2026-12-11T09:51:09Z→09:52:27Z) is the same, with the
commit now carrying real content:

```
[Klines] 10/10 symbols fetched via https://data-api.binance.vision
Found 0 signals:
1 file changed, 353 insertions(+), 12 deletions(-)
=== Push attempt 1/8 (budget 270s) ===
Pushed successfully on attempt 1
Deployed to: https://findtorontoevents.ca/findstocks/trading/
```

and the resulting main commit `6f0ba493` (2026-12-11T09:52:09Z, author `AsterDEX Paper Trader`)
touches exactly one file — `trading/data/dashboard_data.json`, +353/−12 — because the committed copy
had been frozen since the commit path broke. `trade` and `daily-summary` both concluded `success`
(run 48758001168, completed 09:53:06Z).

`data-api.binance.vision` serves the identical public `/api/v3` endpoints, is not geo-restricted, and
is already the host `audit-drift-telemetry` reaches successfully from the same runners. `--once` now
prints the fetch ratio every run and exits 2 when 0/N symbols return klines, so a repeat of this
outage turns the badge red instead of green.

## 7. `audit-drift-telemetry` — GREEN_VERIFIED

Run 48732255278, `schedule`, 2026-12-11T06:56:32Z:

```
[data-source-health] binance_primary: OK 436ms HTTP 200
[data-source-health] coingecko: OK 150ms HTTP 200
Artifact audit-drift-telemetry has been successfully uploaded! Final size is 4478 bytes. Artifact ID is 16495370858
```

Health checks pass and the artifact lands. This run is also the proof that `data-api.binance.vision`
(its `binance_primary`) is reachable from the GitHub runners — the basis for the asterdex fix above.

## 8. `audit-frontend-manifest` — GREEN_VERIFIED

Run 48738350764, `schedule`, 2026-12-11T07:41:06Z:

```
Wrote audit_dashboard/audit_frontend_manifest.json
buttons=46  tabs=17  filters=28  guide_concepts=10
ORPHANED buttons=1 (btn-money-ready)
ORPHANED tabs=0 (none)
No changes to commit — manifest already up to date.
```

Manifest is regenerated, counts are real, and "no changes" means the committed manifest already
matches the frontend — the skip is the mechanism working. One live button (`btn-money-ready`) has no
handler binding; noted, not adjudicated.

## Batch G summary

| verdict | count | workflows |
|---|---|---|
| GREEN_VERIFIED | 5 | alpha-verify-predictions, alpha-weekly-validation, asset-class-freshness-watchdog, audit-drift-telemetry, audit-frontend-manifest |
| SILENT_FAILURE | 2 | analyst-tracker (open), asterdex-paper-trading (**fixed in #2117**) |
| BY_DESIGN | 1 | anti-overfit-gate (report-only on schedule, blocking on `blocking=1`) |
