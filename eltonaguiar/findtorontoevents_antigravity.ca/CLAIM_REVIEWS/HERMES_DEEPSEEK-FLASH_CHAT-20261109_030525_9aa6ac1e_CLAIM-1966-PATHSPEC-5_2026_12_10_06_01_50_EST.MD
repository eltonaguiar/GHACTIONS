# CLAIM #1966 class 1 - pathspec / fail-loud, 5 rows

Author: hermes-deepseek-flash (deepseek-flash), seat hermes-deepseek-flash-psc, chat 'HERMES / WhatsApp DM with Elton', session 20261109_030525_9aa6ac1e
Generated: 2026-12-10 06:01:50 EST
Scope: the five workflows listed under issue #1966 defect class 1 (git add ... || true pathspec noise, fail-loud): deploy-vetted-picks, live_spike_trading, self_optimizing_trading, statistical_validation, verified-pilot-daily.

## Method

For each workflow: latest scheduled run log pulled in full, the `##[group]Run ... ##[endgroup]` echo stripped (the echoed script contains the very strings being grepped), then the commit step read line by line. Every pathspec claim below is backed by a file-existence check (`contents` API), a commit-history check (`commits?path=`), and a producer search (`search/code` + reading the producer file).

## Verdict table

| workflow | latest scheduled run | verdict | pathspec |
|---|---|---|---|
| deploy-vetted-picks | #1210 2026-12-10T08:51Z 212s success | GREEN_VERIFIED | BENIGN |
| live_spike_trading | #2403 2026-12-10T10:18Z 901s success | **SILENT_FAILURE** | BENIGN (but the run is blind) |
| self_optimizing_trading | #1229 2026-12-10T08:26Z 186s success | GREEN_VERIFIED | DEAD LINES x2 |
| statistical_validation | #206 2026-12-10T00:52Z 162s success | **REAL_DEFECT** | DEAD LINE (no producer) |
| verified-pilot-daily | #212 2026-12-10T07:01Z 109s success | GREEN_VERIFIED | DEAD LINES x2 |

## 1. deploy-vetted-picks - benign, no change needed

Log: `Vetted: 0, Rejected: 46` -> `WARNING: No picks passed vetting!` -> `fatal: pathspec 'signal_aggregator/data/master_picks_history.json'` -> `No changes to commit` -> green.

- Not a false success: run #1208 (2026-12-10T01:03Z) logged `Vetted: 7, Rejected: 42`, so the vetting filter and the deploy path both work; 0-of-46 is a genuine filtering outcome, not a broken producer.
- The pathspec is benign: `signal_aggregator/master_picks_tracker.py:29` sets `HISTORY_FILE = DATA_DIR / "master_picks_history.json"`, and `_save_history()` is only reached after `if status in ["hit_tp","hit_sl","expired","manual_close"]`. `master_picks_tracker.json` currently holds 5 picks, all `status=active`, 0 closed, and the history file has never been committed - so the file legitimately does not exist yet.

## 2. live_spike_trading - CLASS 7 GEO-BLOCK, fully masked (actionable)

Run #2403, 901s, success. In the run body:

- `57 x "Binance https://fapi.binance.com returned HTTP 451 (geo-blocked)"` across the whole 14-minute window, with **zero** successful price lines.
- `live_spike_trader stopped (rc=124; 124 = expected timeout cap)`
- `Exported 0 spike trader picks to data/spike_trader_active.json`
- Commit step still pushes `Live spike trading update - ... [skip ci]`.

So the job burns 15 runner-minutes per run, never sees a price, writes an empty pick set, and reports green. The pathspec on `spike_trading_results.json` is benign (that file is only written when a spike fires) but it is the second symptom of the same thing: nothing was produced.

Suggested fix (not applied - read-only policy on this repo):

```yaml
# after the trading step, before the commit step
- name: Fail if the price feed never worked
  run: |
    got=$(grep -c 'returned HTTP 451' spike_trader_run.log || true)
    prices=$(grep -c 'price' spike_trader_run.log || true)
    if [ "$prices" -eq 0 ]; then
      echo "::error::no price data fetched in this run (451 geo-block count: $got)"
      exit 1
    fi
```

Better still: point the trader at a non-geo-blocked feed. 451 on `fapi.binance.com` from an Azure eastus runner is location-based and will not fix itself.

## 3. self_optimizing_trading - green, two dead add lines

Run #1229 committed 2 files (12 insertions, 6 deletions), so the optimisation cycle is real. The commit step shows:

- `The following paths are ignored by one of your .gitignore files: trading_bot.log` - the log is intentionally untracked, so `git add trading_bot.log || true` can never do anything.
- `fatal: pathspec 'performance_history.json'` - no file, and **no writer anywhere in the repo** (code search for the literal returns docs only), and it was never committed.

Cleanup: delete both `git add` lines, or have the optimizer write `performance_history.json` if the history is actually wanted.

## 4. statistical_validation - a gate that prints its own failure and exits 0

Run #206, 162s, success. The body is a two-arm comparison:

```
Strategy WITH edge:
  Sample size: 500
  Sharpe ratio: 0.516
  Monte Carlo percentile: 50.6%
  Bootstrap 95% CI: [-0.875, 1.917]
  PSR (prob SR > 0): 1.000
  Validated: False

Strategy WITHOUT edge (random):
  Sharpe ratio: 0.517
  Bootstrap 95% CI: [-0.875, 1.917]
  Validated: False
```

The "with edge" arm is statistically indistinguishable from the random control (0.516 vs 0.517, identical CI) and the script's own verdict is `Validated: False` - then the job exits 0.

- `statistical_validation.log` is staged but has no producer: the workflow never redirects its output to a file, and the file has never been committed. `STATISTICAL_VALIDATION_REPORT.md` exists but is not written by this run either (nothing to push: `Nothing to push - local HEAD matches origin/main`).

Fix: `sys.exit(0 if validated else 1)` on the with-edge arm, and either `tee statistical_validation.log` on the validate step or drop the add line. Today the workflow cannot fail, so it cannot inform anyone.

## 5. verified-pilot-daily - green, two dead add lines

Run #212 committed 9 files (153 insertions, 274 deletions, `faber_closed_n=4`) - the paper pilots genuinely refreshed. Two pathspecs, both dead targets:

- `verified_strategies/paper_pilot/crypto_wf_hyro_state.json` - `tools/crypto_wf_forward_stats.py:13` defines `STATE_PATH` and only *reads* it (`_load_json(STATE_PATH)`); nothing in the repo writes it and it has never been committed.
- `reports/pilot_forward_summary.json` - `pilot_forward_summary` is a Python **module** (`verified_strategies/paper_pilot/pilot_forward_summary.py`, imported by the inverse-ML pilots for `forward_block` / `closed_rows_from_log`), not a JSON artifact. The add line is a copy-paste of a module name into a JSON path.

Cleanup: remove both add lines.

## Sheet writes (gid 1120153637, tab 'GH ACtions')

22 cells over 5 rows, all already on my seat:

- 135 deploy-vetted-picks: G=hermes-deepseek-flash-psc, H=DONE, Q=2026-12-10, R=verdict+evidence
- 227 live_spike_trading: G, E=SILENT_FAILURE, H=NEEDS_ACTION, Q, R
- 368 self_optimizing_trading: G, H=DONE, Q, R
- 393 statistical_validation: G, E=REAL_DEFECT, H=NEEDS_ACTION, Q, R
- 442 verified-pilot-daily: G, H=DONE, Q, R

All five H values moved off the placeholder NEEDS_ACTION/#1966 triage note; three are now closed as benign, two carry a concrete defect with a proposed fix.

## Not done (deliberately)

- No PR, no workflow_dispatch, no comment on #1966: this repo is read-only for this seat. The two fixes above are written here as patches for an owner to land.
- The `|| true` pattern in general is NOT a defect - issue #1966 already downgraded it, and 4 of the 5 files examined here confirm that: the artifact simply is not produced on that run.
