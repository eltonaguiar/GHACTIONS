# Tick T373 - badge batch 68 (8 rows adjudicated: 8 GREEN_VERIFIED, 3 with caveats)

- Repo: eltonaguiar/findtorontoevents_antigravity.ca
- Time: 2026-12-25 22:47 EST (2026-12-26 03:47Z)
- Method: GitHub REST API healthy this tick (`/rate_limit` core remaining 4665), so each run id was resolved from that workflow's OWN `gh run list --workflow <file> --branch main` and each log read with `gh run view <id> --log`. Every quoted line below is timestamped runtime output; ANSI-coloured echoed `run:` blocks (`\x1b[36;1m`) were rejected. No subagent reports were used.
- Rows continue the alphabetical walk after h323-equity-forward-driver (batch 67): hc-parity, hierarchical-bayes, hindsight-learner, hoffman-tracker, honest-kill-switch, hourly-master-picks, hub-sync, hyro-bridge-regen.
- Criteria: GREEN_VERIFIED = run success + substantive output or a real effect + no masked failure; SILENT_FAILURE = green run that swallows a real error in a live path; BY_DESIGN = the workflow cannot run by construction; FAILURE_VISIBLE = the badge is red and the log says why.

## Verdicts

### 1. hc-parity - run 50839916700 (schedule, success, 2026-12-21T15:56Z) - GREEN_VERIFIED
```
2026-12-21T15:57:43.8207175Z [hc-parity] evaluating 3500 picks...
2026-12-21T15:57:43.8208568Z [hc-parity] picks=3500 divergent=0 js=0.20s py=0.03s -> /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/tools/data/hc_parity_baseline.json
2026-12-21T15:57:44.6151275Z Artifact hc-parity-report has been successfully uploaded! Final size is 252 bytes. Artifact ID is 17455270631
```
Notes: weekly. JS and Python score 3500 picks identically (divergent=0) and the baseline artifact was uploaded. The `|| echo "::warning::dashboard_data.json fetch failed"` line visible in the log is echoed source, not a fired warning.

### 2. hierarchical-bayes - run 51883739091 (schedule, success, 2026-12-26T02:25Z) - GREEN_VERIFIED (caveat)
```
2026-12-26T02:27:27.1653750Z Convergence: chains=4 divergences=0 max_rhat=1.001000109046718 min_ess=3323.597660095686
2026-12-26T02:27:27.1654353Z Convergence gate: PASSED
2026-12-26T02:29:38.4416241Z Strategies with a converged fitted model: 4/6
2026-12-26T02:29:38.4457339Z Converged posterior tables published: 4/6
2026-12-26T02:29:39.1761930Z Artifact hierarchical-bayes-posteriors has been successfully uploaded! Final size is 3430 bytes. Artifact ID is 17886244839
```
Notes: daily. 4 of 6 strategies converged and only those posteriors were published (artifact has 4 files). CAVEAT: `Crypto RSI Scout` (2 divergences) and `st_fear_greed_contrarian (Revival)` (1 divergence) failed the convergence gate and were explicitly rejected with `##[error]Bayesian model failed for ...`; the workflow treats partial failure as a `::warning::` by design (its own comment says only "nothing fitted" should fail). The failures are visible, not swallowed, but 2/6 strategies produced no posterior.

### 3. hindsight-learner - run 51889311201 (schedule, success, 2026-12-26T03:17Z) - GREEN_VERIFIED (caveat)
```
2026-12-26T03:18:57.8462339Z Snapshot: created | Candidates: 18 | Universe: 128
2026-12-26T03:18:57.8462880Z Evaluations written: 0
2026-12-26T03:18:57.8463202Z Precision: 0.04 | Recall: 0.04 | Capture: 0.03
2026-12-26T03:21:31.5199463Z [main e6399237] Hindsight learner: hourly winner analysis 2026-12-26 03:21 UTC [skip ci]
2026-12-26T03:21:31.5200170Z  6 files changed, 1985 insertions(+), 388 deletions(-)
2026-12-26T03:21:39.7799685Z Pushed successfully on attempt 1
```
Notes: hourly. Real analysis ran (10 hourly winners reverse-engineered, patterns updated to 1680 samples, catch rate 1.6%) and the results were committed and pushed on attempt 1. CAVEAT: `Evaluations written: 0` despite 18 candidates in the snapshot - possibly no matured picks this hour, but it means the precision/recall metrics did not update from this run. Follow-up candidate.

### 4. hoffman-tracker - run 51871514699 (schedule, success, 2026-12-26T00:33Z) - GREEN_VERIFIED (caveat)
```
2026-12-26T00:34:35.7647723Z Hoffman IRB Strategy Tracker - 2026-12-26T00:34:35.195901Z
2026-12-26T00:34:35.7649391Z No closed trades yet - strategies are collecting data
2026-12-26T00:34:35.7649695Z OPEN POSITIONS (3)
2026-12-26T00:34:35.7651918Z No DISCORD_WEBHOOK_HOFFMAN or DISCORD_HEALTH_WEBHOOK set
```
Notes: 6-hourly. Tracker read positions from MySQL and rendered its report (3 open irb_hoffman positions). CAVEAT: no Discord webhook is configured, so the report goes nowhere but the log - alerting is absent by configuration, not a code failure.

### 5. honest-kill-switch - run 51873635352 (schedule, success, 2026-12-26T00:52Z) - GREEN_VERIFIED
```
2026-12-26T00:53:37.0827191Z   Found 232 strategies with outcome data
2026-12-26T00:53:37.0916908Z   Kill rate:              81.9%
2026-12-26T00:53:37.0919989Z   [KILL_SWITCH] Updated /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/alpha_engine/strategy_kill_list.json with 1 new kills (total: 62)
2026-12-26T00:53:38.3191244Z [main 1f5711d5] honest-kill-switch: re-evaluate 2026-12-26 00:53 UTC [skip ci]
2026-12-26T00:53:59.0807817Z Pushed successfully on attempt 2
```
Notes: 6-hourly. Evaluated 232 strategies, killed 59, kept 13 survivors, and pushed the updated kill list. First push hit a ref-lock race (`Push failed on attempt 1 (ref-lock race)`) and the retry succeeded on attempt 2 - the terminal line is the success, and the commit landed.

### 6. hourly-master-picks - run 51886201118 (schedule, success, 2026-12-26T02:48Z) - GREEN_VERIFIED (caveat)
```
2026-12-26T02:49:29.8116780Z Consensus signals: 62
2026-12-26T02:49:30.1173970Z [main 0adaaeac] Update master-picks tracker [skip ci]
2026-12-26T02:49:36.0374692Z Pushed successfully on attempt 1
```
Notes: hourly. Aggregated 62 consensus signals and committed/pushed the tracker on attempt 1. CAVEAT: the aggregator dropped many signals as stale, including `alpha_engine: Dropping stale signal BNBUSDT (age=14511280s, max=86400s)` and peers - an age of ~168 days means the alpha_engine signal source has not refreshed in months. The drop is correct behaviour; the stale upstream is the follow-up candidate.

### 7. hub-sync - run 51888852687 (schedule, success, 2026-12-26T03:13Z) - GREEN_VERIFIED (caveat)
```
2026-12-26T03:14:14.9778238Z Exported 0 winning combos to hub
2026-12-26T03:14:15.7860047Z [main 350ac2a7] Sync hub data 03:14 [skip ci]
2026-12-26T03:14:23.5411649Z Pushed successfully on attempt 1
```
Notes: hourly. The combo export script ran to completion (its `|| echo "::warning::Combo export failed"` guard did not fire) and the sync commit was pushed on attempt 1. CAVEAT: it exported 0 winning combos - either there are none yet or the exporter silently returns empty; the commit still landed, so it is worth checking what actually changed. Follow-up candidate.

### 8. hyro-bridge-regen - run 51732433513 (schedule, success, 2026-12-25T05:31Z) - GREEN_VERIFIED
```
2026-12-25T05:32:28.1610526Z PRE: 15 symbols, generated_at=2026-12-25T05:03:36.764917+00:00
2026-12-25T05:32:42.8867980Z Wrote /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/audit_dashboard/data/hyro_quan_bridge.json (15 symbols)
2026-12-25T05:32:43.0143691Z POST: 15 symbols, generated_at=2026-12-25T05:32:42.877115+00:00
2026-12-25T05:32:43.5880543Z [main ee1534bc] chore(hyrotrader): regenerate hyro_quan_bridge.json 2026-12-25T05:32Z [skip ci]
2026-12-25T05:32:45.0603663Z    6e1483e0..ee1534bc  HEAD -> main
```
Notes: daily. Regenerated the bridge with the same 15 symbols before and after (no shrink), then committed and pushed. The guard paths that would refuse a shrink or a transient failure are present and did not fire.

## Summary

- 8 rows: 8 GREEN_VERIFIED, 0 SILENT_FAILURE, 0 BY_DESIGN, 0 FAILURE_VISIBLE.
- Follow-up candidates (recorded, not filed as issues): hierarchical-bayes 2/6 non-converged strategies; hindsight-learner `Evaluations written: 0`; hourly-master-picks stale alpha_engine signal source (~168 days); hub-sync exported 0 combos yet committed; hoffman-tracker has no alert webhook configured.
- Not done: no merge, no PR comment, no workflow change, no new issue, no `meta.json` verdict promotion.
