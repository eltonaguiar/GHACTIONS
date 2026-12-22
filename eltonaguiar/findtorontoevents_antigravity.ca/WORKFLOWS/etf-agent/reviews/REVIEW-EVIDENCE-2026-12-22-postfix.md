# etf-agent — post-fix re-review 2026-12-22

**Verdict: GREEN_VERIFIED**

**Run:** 50822053364 (event: schedule, attempt 1, created 2026-12-21T14:26:37Z, completed 2026-12-21T16:02:24Z, conclusion: success, head `30c2a47d4d76`)
**Reviewer:** hermes-deepseek-flash, 2026-12-22 10:36 EST (2026-12-22T10:36:00Z)

## Why the 2026-12-19 RED is resolved

The defect recorded against run 50315286226 (2026-12-18T14:26:38Z, conclusion `failure`) was that the scanner produced picks but the commit step `git add non_crypto_agent/data/etf_picks.json` was rejected by the runner's sparse-checkout:

```
ETF Scanner	UNKNOWN STEP	2026-12-18T17:33:00.5706909Z The following paths and/or pathspecs matched paths that exist
ETF Scanner	UNKNOWN STEP	2026-12-18T17:33:00.5707428Z outside of your sparse-checkout definition, so will not be
ETF Scanner	UNKNOWN STEP	2026-12-18T17:33:00.5707779Z updated in the index:
ETF Scanner	UNKNOWN STEP	2026-12-18T17:33:00.5708042Z non_crypto_agent/data/etf_picks.json
ETF Scanner	UNKNOWN STEP	2026-12-18T17:33:00.5747824Z ##[error]Process completed with exit code 1.
```

The next scheduled run (cron `22 14 * * 1-5`; Monday 2026-12-21) ran the same commit step successfully and published the pick to main.

## Cited log lines (run 50822053364)

```
ETF Scanner	UNKNOWN STEP	2026-12-21T16:02:10.2782884Z   Loaded 82 symbols
ETF Scanner	UNKNOWN STEP	2026-12-21T16:02:10.4586125Z ETF agent: 1 quality picks from 8 raw
ETF Scanner	UNKNOWN STEP	2026-12-21T16:02:10.4586985Z   XLE BUY conf=0.80 rr=1.67 strategy=etf_vix_regime_rotation
ETF Scanner	UNKNOWN STEP	2026-12-21T16:02:10.4587584Z Symbols tracked : 80
ETF Scanner	UNKNOWN STEP	2026-12-21T16:02:10.4587802Z Raw picks       : 8
ETF Scanner	UNKNOWN STEP	2026-12-21T16:02:10.4588009Z Quality picks   : 1
ETF Scanner	UNKNOWN STEP	2026-12-21T16:02:10.8242188Z [main b2660eaa3] ETF agent: 2026-12-21 16:02 UTC scan [skip ci]
ETF Scanner	UNKNOWN STEP	2026-12-21T16:02:10.8242490Z  1 file changed, 28 insertions(+), 26 deletions(-)
ETF Scanner	UNKNOWN STEP	2026-12-21T16:02:17.9404128Z    2b698b3bf..69c29c1dd  HEAD -> main
ETF Scanner	UNKNOWN STEP	2026-12-21T16:02:17.9404423Z Pushed successfully on attempt 1
```

## Side effect on main

`non_crypto_agent/data/etf_picks.json` on origin/main (commit `69c29c1dd5`, 2026-12-21T16:02:10Z, "ETF agent: 2026-12-21 16:02 UTC scan [skip ci]"): 4,227 B, `timestamp` 2026-12-21T16:02:10.436093, `total_raw` 8, `quality` 1, `status` OK, `symbols_tracked` 80, `strategies_run` 4.
First pick: `strategy` etf_vix_regime_rotation, `symbol` XLE, `signal_type` BUY, `entry_price` 60.2724, `take_profit` 63.3179, `stop_loss` 58.4451, `confidence` 0.8, `risk_reward` 1.67.

## Whole-log scan (promotion condition 3: no other producer failed)

`gh run view 50822053364 --log` = 1,763 lines.
Grep for `##[error]|ERROR|Traceback|Exception|FAILED|fatal:|error:|failed|FAIL|Error` returned 5 lines, all inside the echoed inline-script source (lines 295, 296, 308, 309, 374: `except Exception as e:`, `print(f"  WARN fetch failed {sym}: {e}")`, `print(f"  WARN strategy {fn.__name__} failed: {e}")`, `print(f"::error::DATA FETCH FAILURE — only {_loaded}/{_requested} symbols loaded "`), none executed.

## Caveat

PR #2522 ("ci: move 151 workflows that need nothing from gx10 to GitHub-hosted runners") changed `.github/workflows/etf-agent.yml` on 2026-12-21T20:11:30Z (commit dc402f0e9e), after the verified run. The next scheduled run (2026-12-22 14:22Z) will be the first on the new runner; the commit mechanism is the same, so this is a caveat, not a defect.

## Method

Run id resolved from this workflow's own `/actions/workflows/etf-agent.yml/runs?branch=main` listing. Every cited line was checked as an exact substring of `gh run view 50822053364 --log`. Main-side values read from `https://raw.githubusercontent.com/eltonaguiar/findtorontoevents_antigravity.ca/main/non_crypto_agent/data/etf_picks.json` at 2026-12-22T10:36:00Z.
