# Tick T348 - badge batch 48 (8 scheduled rows adjudicated)

- Repo: eltonaguiar/findtorontoevents_antigravity.ca
- Time: 2026-12-25 07:02-07:40 EST (12:02-12:40Z)
- Queue at start: 0 open PRs (#2761 landed); issues #2757, #2741, #2576.
- Method: run id resolved from each workflow's OWN runs endpoint (`gh run list --workflow <file>`), then `gh run view <id> --log`; every cited line below is a verbatim runtime log line (timestamped, not source echo). A green badge alone was never accepted.
- Also re-checked the "known-unfixed" deploy-riseoftheclaw defect (run 48573585478): already RESOLVED and recorded at T330; current run 51780924412 logs `Found 1 artifact(s)` and `audit/index.html attempt 1: HTTP 200`, so nothing new to report there.

## Verdicts

### 1. dashboard-pick-trader - run 51779447075 (schedule, success) - GREEN_VERIFIED
```
2026-12-25T11:42:16.4535924Z dashboard payload OK: 20 active picks (generated_at=2026-12-25T09:03:47.061038+00:00)
2026-12-25T11:42:18.4095065Z 20x portfolio: 3 open positions, cooldown=NO
2026-12-25T11:42:18.4096081Z Fetched 14 live prices
2026-12-25T11:42:18.4096579Z SUMMARY: 0 new 1x entries, 0 new 20x entries
2026-12-25T11:42:25.2682658Z ef0fef1bb..c1eba499f  HEAD -> main
2026-12-25T11:42:25.2684155Z Pushed successfully on attempt 1
```
Payload gate passed on 20 active picks; prices fetched; portfolio committed. Caveat: all three binance endpoints were geo-blocked (`[API] binance failed: HTTP Error 451` for binance, binance_mirror1, binance_mirror2) yet 14 prices were still fetched, so the price source is not the primary one.

### 2. data-pipeline-test - run 51738719260 (schedule, success) - GREEN_VERIFIED (via fallbacks)
```
2026-12-25T06:24:34.4526156Z === DATA SOURCE HEALTH ===
2026-12-25T06:24:34.4526316Z OK BTC/USDT: 300 rows
2026-12-25T06:24:34.4526459Z OK ETH/USDT: 300 rows
2026-12-25T06:24:34.4526592Z OK EUR/USD: 43 rows
2026-12-25T06:24:43.9038761Z Pushed successfully on attempt 1
```
All three probes returned rows and the health report was committed. Caveat: the primary sources failed hard first - `ERROR:data_fetcher_enhanced:binance: All 5 attempts failed` (HTTP 451, restricted location) and alphavantage 5x on its premium endpoint - so the OK rows come from okx and frankfurter fallbacks, not the primaries.

### 3. decile-separation-test - run 51742620122 (schedule, success) - GREEN_VACUOUS
```
2026-12-25T06:51:47.1905409Z Decile separation report saved to alpha_engine/data/decile_test.json
2026-12-25T06:51:47.1907854Z Top decile PF: 0.00
2026-12-25T06:51:47.1908148Z Bottom decile PF: 0.00
2026-12-25T06:51:56.5838910Z Pushed successfully on attempt 1
```
Both deciles printed 0.00 - the metric that is the whole point of the test separated nothing, and the step still concluded success. The green badge proves only that the script ran; it cannot distinguish a working edge from no data.

### 4. deploy-battleground-ftp - run 51775132388 (schedule, success) - GREEN_VERIFIED
```
2026-12-25T11:07:03.6717668Z Uploaded data/active_picks.json (5186 bytes)
2026-12-25T11:07:03.6755835Z findtorontoevents.ca/battleground/ deployed
2026-12-25T11:07:11.3031103Z ***/battleground/ deployed
2026-12-25T11:07:20.1536496Z findtorontoevents.ca/battleground/:  200
2026-12-25T11:07:20.1537873Z GitHub Pages:                        200
2026-12-25T11:07:20.1540067Z live on 3/3 hosts
```
Upload happened (a real file, not 'skipped unchanged' - the other files were skipped as unchanged, which is the manifest working) and all 3 hosts returned 200.

### 5. deploy-vetted-picks - run 51757915624 (schedule, success) - GREEN_VERIFIED with a swallowed failure
```
2026-12-25T08:52:25.3494379Z Vetted: 1, Rejected: 70
2026-12-25T08:52:25.3553168Z ERROR:__main__:Error sending to Discord: No module named 'numpy'
2026-12-25T08:52:25.4163742Z No changes to commit
2026-12-25T08:52:25.4314730Z Vetted picks deployment completed at 2026-12-25 08:52 UTC
```
DEFECT: the Discord notification step dies on `No module named 'numpy'` (numpy is not installed in this workflow's env even though price fetching imports it transitively) and the run still concludes success. 70 of 71 candidates rejected, so 'No changes to commit' is expected. Worth a fix: install numpy or make the notify step fail loudly.

### 6. etf-agent - run 51604396024 (schedule, success) - GREEN_VERIFIED
```
2026-12-24T14:28:30.4545850Z Loaded 82 symbols
2026-12-24T14:28:30.5790049Z ETF agent: 0 quality picks from 7 raw
2026-12-24T14:28:30.5790928Z Symbols tracked : 80
2026-12-24T14:28:30.5792673Z Performance note: Live WR: 41.7% (5/12 closed), PF 0.34, -11.41% PnL ...
2026-12-24T14:28:36.4191395Z Pushed successfully on attempt 1
```
Scan ran on 82 symbols, report committed. The workflow itself reports 0 quality picks and poor live performance (41.7% WR, PF 0.34) - strategy quality, not CI. Separately: the latest etf-agent run 51675961148 (push, 2026-12-24T22:10Z) concluded FAILURE.

### 7. forward-signal-scanner - run 51772845851 (schedule, success) - GREEN_VERIFIED
```
2026-12-25T11:03:33.0010395Z TOTAL                                                   10596  35.3% +2090.82%
2026-12-25T11:03:33.0011038Z VERDICT: PROFITABLE - +2090.82% across 10596 trades (35% WR)
2026-12-25T11:03:33.0011649Z Exported to .../incubator/backtest_results/forward_signals.json
2026-12-25T11:03:43.2074913Z Pushed successfully on attempt 1
```
The scan ran over 10596 trades and exported its results. Caveat before anyone trusts the headline: the per-strategy rows printed immediately above the TOTAL were negative (e.g. `KimiVolatilityMomentumBlendStrategy 126 109 20% -171.15% -2.40`, `VerifiedEmaStackStrategy 153 137 21% -192.24% -2.36`), so the +2090.82% aggregate is dominated by something not visible in the tail and needs a source check.

### 8. fx-cost-overlap - run 51620407263 (schedule, success) - GREEN_NO_MEASUREMENT
```
2026-12-24T16:02:26.5414893Z decision cost: None bp | verdict: BLOCKED_NO_REPRESENTATIVE_SESSION
2026-12-24T16:02:26.5415747Z strategy chain: NOT RUN - status BLOCKED_NO_REPRESENTATIVE_SESSION (OFF_SESSION_OUTSIDE_OVERLAP)
2026-12-24T16:02:26.5888455Z status        : BLOCKED_NO_REPRESENTATIVE_SESSION OFF_SESSION_OUTSIDE_OVERLAP
2026-12-24T16:02:32.9221446Z Pushed successfully on attempt 1
```
The workflow is honest about it (it names the block and commits an `overlap_blocked` report), but the green badge proves nothing was measured: `decision cost: None bp`, strategy chain NOT RUN. The 16:01Z schedule lands outside the London/NY overlap. Separately: the latest fx-cost-overlap run 51676083898 (push, 2026-12-24T22:11Z) concluded FAILURE.

## Side checks (not scheduled rows)

- db-password-leak-guard - run 51777925304 (pull_request, success): `OK - no new hardcoded DB password literals.` Guard works; no trigger schedule, so it is not part of the badge backlog. Leak work stays closed per owner directive.
- deploy-fc-frontend - run 51720931688 (push, success): `Deployed 16 files to findtorontoevents.ca/fc/` and `https://findtorontoevents.ca/fc/ -> HTTP 200`. Push-triggered, not a scheduled row.
- deploy-bestiejob-page (last run 45782977682, 2026-11-26) and deploy-fc-api-env-godaddy (last run 45782984062, 2026-11-26) are workflow_dispatch-only. Their green badges rest on month-old manual runs (`No changes to deploy.` / `OK DB connected`); no run exists since. Flagged as stale, not failed.

## Backlog movement

8 more scheduled rows adjudicated (41 -> 49 by the earlier count of batch-recorded slugs): 5 GREEN_VERIFIED, 1 GREEN_VERIFIED-via-fallback, 1 GREEN_VACUOUS, 1 GREEN_NO_MEASUREMENT. New defect found: deploy-vetted-picks Discord notify (`No module named 'numpy'`) swallowed by a green run.
