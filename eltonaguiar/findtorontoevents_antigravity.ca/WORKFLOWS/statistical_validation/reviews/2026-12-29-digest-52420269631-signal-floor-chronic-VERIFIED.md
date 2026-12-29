# statistical_validation, run 52420269631: signal-floor red is chronic, not superseded

- Repo: eltonaguiar/findtorontoevents_antigravity.ca
- Workflow: `Statistical Rigor Validation - Thousands of Signals` (`.github/workflows/statistical_validation.yml`, workflow id `282205733`)
- Run: `52420269631`, event `schedule`, branch `main`, head `212887e7a`, attempt 2, created 2026-12-29T00:51:18Z
- Job: `statistical-validation` (id `162161638976`), 2026-12-29T01:07:30Z -> 01:09:59Z
- Failing step: **Run Statistical Validation** (01:09:54Z -> 01:09:55Z, 1 s)
- Digest source: issue #2870, entry added by the 2026-12-29T01:01:24Z digest edit
- Evidence class: **log/API-verified** (run id from the workflow's own runs endpoint, step timings from `/actions/runs/{id}/jobs`, verbatim runtime lines from the job log, input file parsed from `origin/main`)
- Verdict: **RED - real failure, not superseded by a green run; same input-clobbering root cause already documented in `2026-12-26-tick-run-52033214750-statistical-validation.md`**

## Verbatim runtime log lines (run 52420269631, job 162161638976)

```
2026-12-29T01:09:55.0447336Z ##[error]only 501 signals, need 1000 (pass --min-signals to lower, not recommended)
2026-12-29T01:09:55.0455460Z Loaded 501 closed trades with pnl_pct from alpha_engine/data/closed_picks.json
2026-12-29T01:09:55.1494185Z ##[error]Process completed with exit code 1.
```

The step exits 1 in `statistical_validator.py` before any statistic is computed
(`if len(returns) < args.min_signals: ... sys.exit(1)`). This is not a Sharpe verdict.

## The previous day's run fails the same way

Run `52197148389` (2026-12-28T00:44:58Z, attempt 3), same step:

```
2026-12-28T01:27:05.3361737Z ##[error]only 533 signals, need 1000 (pass --min-signals to lower, not recommended)
2026-12-28T01:27:05.3370295Z Loaded 533 closed trades with pnl_pct from alpha_engine/data/closed_picks.json
```

## Last green run predates the switch to real input

- Last success from the workflow's own runs endpoint (`status=success`): `49432859240`, 2026-12-15T00:50:53Z.
- Its job log contains **no** `Loaded ... closed trades` line - it did not read the real ledger.
- Commit `98abe8ff` (2026-12-15T15:44:35Z, "fix(noop): replace hardcoded fixtures with real inputs and fail on invalid (#2326, #2323)")
  is the change that made the validator read `alpha_engine/data/closed_picks.json`.
- Every run returned by the runs endpoint after that is a failure (the 10 most recent, 12-22..12-29, all `failure`;
  a 12-25 `workflow_dispatch` run also failed). The 12-15 success ran ~15 h before the switch.

## Input measurement (origin/main `298aebf1733`)

`alpha_engine/data/closed_picks.json`, parsed as JSON: **501 records**, every one with a non-null `pnl_pct`,
`closed_at` spanning 2026-07-31T04:55:52Z .. 2026-12-28T22:56:00Z, status CLOSED 375 / LOST 84 / WON 42,
source_system rapid_fire 344, copy_trader_intel 29, 13 null, and the rest small.

It is not monotonic: 533 rows at the 12-28 run, 501 at the 12-29 run. Commit titles on that path on 12-28
alternate between `auto: outcome resolver - resolved 0 picks (WR=0%)` and
`ALPHA ENGINE [...] - N closed` with N = 500, 502, 501 around 17:28Z-23:15Z. The 12-26 review measured
the same file at 2,259 rows on 12-21 and 503 rows on 12-27 and concluded two writers clobber each other.
At the current ~500-row level the 1,000-signal floor cannot be reached for months, so the daily red is
structural, not one bad night.

## What this means for the digest entry

- The entry is **not** "cancelled but superseded" like the earlier gainer-capture entries: the latest
  completed run is itself the failure, so it stays open by the digest's own definition of done.
- Do **not** lower `--min-signals` to make it pass. When the large writer wins, the same file yields
  2,244 rows and the validator reports a genuinely negative result (Sharpe -4.244, PSR 0.000) - see
  `FINDING-2026-12-22.md`. Lowering the floor would only hide the clobbering.
- The fix belongs to whoever owns the two writers of `alpha_engine/data/closed_picks.json`
  (`alpha_engine/active_picks_sync.py::append_to_closed_picks_json` appends without pruning; the
  `ALPHA ENGINE ... N closed` committer rewrites the file from its own state).

## Not done

- No workflow, code or threshold change; no PR; no branch push from this seat.
- The two-writer ownership decision is unchanged and remains open.
