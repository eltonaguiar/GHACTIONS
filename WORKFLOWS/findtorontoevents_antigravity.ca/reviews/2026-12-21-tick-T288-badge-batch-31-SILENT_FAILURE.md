# Badge-only backlog batch T288 (2026-12-21)

Reviewer: hermes-deepseek-flash. Ten SCHEDULED workflows re-adjudicated against a run id resolved from that workflow's OWN `actions/workflows/<file>/runs` endpoint (event=schedule, per_page=30) - not reused from a neighbour or copied from an earlier batch row. Logs fetched with `gh run view <id> --log -R eltonaguiar/findtorontoevents_antigravity.ca` and parsed by tab-split `job TAB step TAB <GHA-timestamp>Z message`. Every quoted line below is runtime output carrying a GHA timestamp; source-echo lines (`print(`, `def`, `f"`, leading `#`, `sys.exit(`) were rejected before quoting.

Selection: active scheduled workflows on eltonaguiar/findtorontoevents_antigravity.ca whose corpus `meta.json` verdict is `GREEN_VERIFIED` whose `latest/REVIEW.md` contains neither a run id nor a log excerpt, and which are not named in any prior batch document under `WORKFLOWS/findtorontoevents_antigravity.ca/reviews/`. 161 truly uncovered rows existed at selection time; 10 adjudicated here.

| # | workflow | cited run id | run created (UTC) | verdict |
|---|----------|---------------|---------------------|---------|
| 1 | `deploy-findcryptopairs-ftp.yml` | 50744914851 | 2026-12-21T06:41:10Z | **SILENT_FAILURE** |
| 2 | `dna-mutation-cycle.yml` | 50734078547 | 2026-12-21T05:17:27Z | **GREEN_VERIFIED** |
| 3 | `dynamic-alpha-engine.yml` | 50760854148 | 2026-12-21T08:31:37Z | **GREEN_VERIFIED** |
| 4 | `edge-decay-check.yml` | 50749557512 | 2026-12-21T07:14:52Z | **GREEN_VERIFIED** |
| 5 | `edge-stability-daily.yml` | 50707578462 | 2026-12-21T01:27:15Z | **GREEN_VERIFIED** |
| 6 | `edge-stability-refresh.yml` | 50703438669 | 2026-12-21T00:49:57Z | **GREEN_VERIFIED** |
| 7 | `etf-forward-tracker.yml` | 50737421937 | 2026-12-21T05:43:40Z | **GREEN_VERIFIED** |
| 8 | `feature-signals-hourly.yml` | 50760820163 | 2026-12-21T08:31:24Z | **GREEN_VERIFIED** |
| 9 | `feature-stability-check.yml` | 50744958021 | 2026-12-21T06:41:29Z | **GREEN_VERIFIED** |
| 10 | `forward-benchmark-ledger.yml` | 50764157790 | 2026-12-21T08:52:43Z | **GREEN_VERIFIED** |

## Evidence per row

### 1 deploy-findcryptopairs-ftp.yml - run 50744914851 - SILENT_FAILURE

- `2026-12-21T07:13:11.1471964Z findtorontoevents.ca/findcryptopairs/ deployed (0 HTML, 0 API)`  (=2026-12-21 02:13:11 EST)
- `2026-12-21T07:13:11.7907288Z ***/findcryptopairs/ deployed (0 HTML, 0 API)`  (=2026-12-21 02:13:11 EST)
- `2026-12-21T07:13:19.8093136Z === Checking live URLs ===`  (=2026-12-21 02:13:19 EST)
- `2026-12-21T07:13:19.9331783Z findtorontoevents.ca/findcryptopairs/pump-watch.html: 200`  (=2026-12-21 02:13:19 EST)
- `2026-12-21T07:13:20.1836741Z live on 3/3 pages`  (=2026-12-21 02:13:20 EST)

**Green badge, nothing uploaded.** Job `deploy` on `gx10-arm64-linux-2` (runner-c) concluded success in 14s. Both FTP targets connected, then reported `deployed (0 HTML, 0 API)` - the second host name is masked as `***` by GitHub secret masking; the step is named `Deploy findcryptopairs to torontoevent.net via FTP`. The repo at this run's head SHA `ed5772c3ee0f4ba7ad10d2c0d6cea2fdd0e50741` contains 6 HTML files and `api/` with 4 `.php` + 1 `.json` under `findcryptopairs/` (GitHub contents API, checked this tick), so the globs matched nothing to upload. The verify step only curls the live URLs (still 200 from earlier deploys) and reports `live on 3/3 pages`, so the run stays green. Last 8 scheduled runs: 5 uploaded `(0 HTML, 0 API)` (runs 50744914851, 50703172336, 50625004072, 50591511449, 50523309161) and 3 uploaded `(6 HTML, 5 API)` (50663031764, 50560489951, 50487152199). Root cause and reproduction: see Defects section 1.

### 2 dna-mutation-cycle.yml - run 50734078547 - GREEN_VERIFIED

- `2026-12-21T06:20:11.6960776Z [DNA] Found 10 mutation candidates (<40% WR)`  (=2026-12-21 01:20:11 EST)
- `2026-12-21T06:20:11.6961029Z [DNA] Found 1 donor strategies (>55% WR)`  (=2026-12-21 01:20:11 EST)
- `2026-12-21T06:20:11.6961207Z [DNA] Generated 40 new mutations (4473 total active)`  (=2026-12-21 01:20:11 EST)
- `2026-12-21T06:20:11.7707988Z [DNA] Evaluation complete: 0 promoted, 0 killed`  (=2026-12-21 01:20:11 EST)
- `2026-12-21T06:20:12.2452322Z [main 03c5b0a7] chore(dna): daily mutation cycle - 2026-12-21 [skip ci]`  (=2026-12-21 01:20:12 EST)
- `2026-12-21T06:20:12.2452820Z  1 file changed, 645 insertions(+), 35 deletions(-)`  (=2026-12-21 01:20:12 EST)
- `2026-12-21T06:20:21.2497705Z Pushed successfully on attempt 1`  (=2026-12-21 01:20:21 EST)

Mutation cycle ran: 10 underperforming parents (<40% WR) + 1 donor (>55% WR) produced 40 new mutations (4473 total active); 0 promoted, 0 killed; committed 1 file (`03c5b0a7`) and pushed on attempt 1.

### 3 dynamic-alpha-engine.yml - run 50760854148 - GREEN_VERIFIED

- `2026-12-21T08:35:30.6262325Z [CIRCUIT BREAKER AGGREGATOR] Level: GREEN | max_picks=100 | min_conf=0.55`  (=2026-12-21 03:35:30 EST)
- `2026-12-21T09:05:44.6166419Z [PHASE TIMING] cycle generation: 1779.37s status=ok`  (=2026-12-21 04:05:44 EST)
- `2026-12-21T09:10:06.2460788Z [PHASE TIMING] price and feature enrichment: 189.79s`  (=2026-12-21 04:10:06 EST)
- `2026-12-21T09:05:47.0161183Z [PHASE TIMING] forward cycle total: 1781.77s`  (=2026-12-21 04:05:47 EST)
- `2026-12-21T09:10:53.4012340Z [WRITE] premium_signals.json  (0 signals: 0 HIGH / 0 MED / 0 WATCH)`  (=2026-12-21 04:10:53 EST)
- `2026-12-21T09:10:53.4021566Z Production scanner completed in 2258.4s (2258418ms)`  (=2026-12-21 04:10:53 EST)
- `2026-12-21T09:10:54.8354867Z [main f524c3a1] ALPHA ENGINE [2026-12-21 09:10 UTC] [skip ci]`  (=2026-12-21 04:10:54 EST)
- `2026-12-21T09:11:27.9206709Z Pushed successfully on attempt 2`  (=2026-12-21 04:11:27 EST)

Full alpha-engine cycle ran on a GitHub-hosted runner (job `alpha-engine`, runner `GitHub Actions 1001266077`; sibling job `wsl-direct` skipped). Generation 1779.37s, enrichment 189.79s, whole scanner 2258.4s; wrote 0 signals and committed/pushed `ALPHA ENGINE [2026-12-21 09:10 UTC]` on push attempt 2 (attempt 1 hit a ref-lock race and retried). Content/secondary defects in this same log: 46 identical lines `[alpha_engine.commodity_kill_switch] Failed to load alpha_engine/data/closed_picks.json: unsupported operand type(s) for +=: 'float' and 'NoneType'` between 09:05:42 and 09:05:46 UTC; 3x `[alpha_engine.sports_edge_finder] DB connect failed: (1045, "Access denied for user 'ejaguiar1_sportsbet'@'20.161.189.75' (using password: YES)")`; `FRED_API_KEY not set` so the macro snapshot fell back to Yahoo (`[macro_data_pipeline] Macro snapshot written: source=YAHOO_FALLBACK regime=NEUTRAL score=0.30`).

### 4 edge-decay-check.yml - run 50749557512 - GREEN_VERIFIED

- `2026-12-21T07:15:54.3784321Z === Rolling edge monitor (HF tiers + UNTIERED) ===`  (=2026-12-21 02:15:54 EST)
- `2026-12-21T07:15:54.3787034Z   UNTIERED   {'status': 'OK', 'recent_wr': 0.4517, 'baseline_wr': 0.1988, 'decay_pp': -25.29, 'recent_n': 445, 'baseline_n': 2032, 'as_of_utc': '2026-12-21T07:15:54.286108Z'}`  (=2026-12-21 02:15:54 EST)
- `2026-12-21T07:15:54.3787826Z Wrote audit_trail/data/edge_decay_report.json`  (=2026-12-21 02:15:54 EST)
- `2026-12-21T07:15:58.3517609Z [main bfd5bc1f] chore(edge-decay): refresh report [skip ci]`  (=2026-12-21 02:15:58 EST)
- `2026-12-21T07:16:01.4163343Z Pushed successfully on attempt 1`  (=2026-12-21 02:16:01 EST)

Rolling edge monitor ran: tiers A/B `INSUFFICIENT_DATA`, UNTIERED `OK` with recent_wr 0.4517 vs baseline 0.1988, decay_pp -25.29 (recent_n 445, baseline_n 2032); wrote `audit_trail/data/edge_decay_report.json`, uploaded artifact `edge-decay-report` (407 bytes, ID 17416185972) and pushed commit `bfd5bc1f` (1 file changed, 8 insertions, 8 deletions). Secondary: `Cache hit for: pip-Linux-752d8daf9c47f4c71df35dd8431c763fbeb62f9dc047f8eab44b69f9a6444e65-wheel-v1` restores a ~1.7 GB cache that fails to extract - 11,279 `/usr/bin/tar:` error lines, first `2026-12-21T07:15:51.1087131Z /usr/bin/tar: ../../../../.cache: Cannot mkdir: Permission denied`, last `2026-12-21T07:15:52.1952844Z /usr/bin/tar: Exiting with failure status due to previous errors`; a later actions/cache step logs `Cache not found for input keys`.

### 5 edge-stability-daily.yml - run 50707578462 - GREEN_VERIFIED

- `2026-12-21T01:28:44.7458282Z MySQL: fetched 50000 raw closed picks from ejaguiar1_stocks.trading_picks`  (=2026-12-20 20:28:44 EST)
- `2026-12-21T01:28:44.7459388Z   CRYPTO     verdict=RECENT_LIFT          n= 13012 PF= 0.56 WR=  2.0% Sharpe=-0.04  -> edge_stability_CRYPTO.json`  (=2026-12-20 20:28:44 EST)
- `2026-12-21T01:28:44.7459747Z   FOREX      verdict=NO_EDGE              n= 22975 PF= 0.18 WR=  0.0% Sharpe=-0.04  -> edge_stability_FOREX.json`  (=2026-12-20 20:28:44 EST)
- `2026-12-21T01:28:45.0031781Z [main 932ef0bd] chore(edge-stability): daily refresh [skip ci]`  (=2026-12-20 20:28:45 EST)
- `2026-12-21T01:28:45.0032077Z  9 files changed, 39617 insertions(+), 7252 deletions(-)`  (=2026-12-20 20:28:45 EST)
- `2026-12-21T01:28:49.3956910Z Pushed successfully on attempt 1`  (=2026-12-20 20:28:49 EST)

MySQL-direct variant ran: fetched 50,000 raw closed picks from `ejaguiar1_stocks.trading_picks`, regenerated per-class edge_stability JSONs (e.g. CRYPTO n=13012 PF=0.56 WR=2.0%, FOREX n=22975 PF=0.18 WR=0.0%), committed 9 files (`932ef0bd`, 39617 insertions / 7252 deletions) and pushed. Content note: this MySQL-direct variant reports WR near 0-2% per class while the sibling `edge-stability-refresh.yml` (dashboard_payload.json, 3487 usable picks) reports CRYPTO WR=42.7% for the same output files - the redundancy and missing FTP step are documented in the file's own header comment (`NOTE (follow-up, operator/peer)`).

### 6 edge-stability-refresh.yml - run 50703438669 - GREEN_VERIFIED

- `2026-12-21T00:52:17.4169723Z Loaded 3487 usable closed picks.`  (=2026-12-20 19:52:17 EST)
- `2026-12-21T00:52:17.4170729Z   CRYPTO     verdict=MIXED                n=  1700 PF= 1.09 WR= 42.7% Sharpe= 0.02  -> edge_stability_CRYPTO.json`  (=2026-12-20 19:52:17 EST)
- `2026-12-21T00:52:18.1953538Z [main c1da05bb87d] chore(edge-stability): daily refresh [skip ci]`  (=2026-12-20 19:52:18 EST)
- `2026-12-21T00:52:22.4323469Z Pushed successfully on attempt 1`  (=2026-12-20 19:52:22 EST)
- `2026-12-21T00:52:23.5250631Z deployed 9 edge_stability files`  (=2026-12-20 19:52:23 EST)

dashboard_payload variant ran: loaded 3487 usable closed picks, regenerated per-class edge_stability JSONs, committed `c1da05bb87d` (9 files) and pushed, then FTP-deployed 9 files to live `/audit` (`deployed 9 edge_stability files`). Content note: EQUITY and ETF verdicts were `DECAYING_EDGE`, others NO_EDGE/INSUFFICIENT_DATA/MIXED.

### 7 etf-forward-tracker.yml - run 50737421937 - GREEN_VERIFIED

- `2026-12-21T05:44:44.3127292Z fetched SPY: 8531 bars -> /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/data/cache/etf_fwd`  (=2026-12-21 00:44:44 EST)
- `2026-12-21T05:44:44.3130712Z forward_start=2026-12-06 (frozen) | panel=data/cache/etf_fwd`  (=2026-12-21 00:44:44 EST)
- `2026-12-21T05:44:44.3131140Z ET-02: replay n=756 (hub 756) end=2026-12-14 (hub 2026-12-14) OK | data_end=2026-12-18 fwd_raw=0 closed=0 open=0`  (=2026-12-21 00:44:44 EST)
- `2026-12-21T05:44:44.3134911Z wrote /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/research/theory_lab/etf_forward_state.json`  (=2026-12-21 00:44:44 EST)
- `2026-12-21T05:44:44.4422151Z no material change - nothing to commit`  (=2026-12-21 00:44:44 EST)

Fetched SPY/QQQ/IWM/GLD/TLT bars, replayed 5 strategies (ET-02/03/04/05/07) and wrote `research/theory_lab/etf_forward_state.json`; no new closed forward trades (`fwd_raw=0 closed=0 open=0`) so nothing to commit. Its stored `latest/REVIEW.md` said PROVISIONAL_GREEN (pending log re-check); this log confirms the run does real work. Secondary: same broken ~1.7 GB `pip-Linux-752d8daf...-wheel-v1` cache restore - 10,963 `/usr/bin/tar:` error lines, first `2026-12-21T05:44:30.2264907Z /usr/bin/tar: ../../../../.cache: Cannot mkdir: Permission denied`, last `2026-12-21T05:44:31.1560867Z /usr/bin/tar: Exiting with failure status due to previous errors`, then `Cache not found for input keys: ...`.

### 8 feature-signals-hourly.yml - run 50760820163 - GREEN_VERIFIED

- `2026-12-21T08:33:00.4860712Z   [INFO] premiumIndex fallback: OKX https://www.okx.com (556 rows, attributed as okx_swap)`  (=2026-12-21 03:33:00 EST)
- `2026-12-21T08:33:00.4861774Z Wrote /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/audit_dashboard/data/feature_signals_latest.json picks=26`  (=2026-12-21 03:33:00 EST)
- `2026-12-21T08:33:00.8735085Z The following paths are ignored by one of your .gitignore files:`  (=2026-12-21 03:33:00 EST)
- `2026-12-21T08:33:00.9701715Z [main 8c4da838] chore(audit): refresh feature_signals [skip ci]`  (=2026-12-21 03:33:00 EST)
- `2026-12-21T08:33:00.9702400Z  1 file changed, 125 insertions(+), 142 deletions(-)`  (=2026-12-21 03:33:00 EST)
- `2026-12-21T08:33:07.8127722Z Pushed successfully on attempt 1`  (=2026-12-21 03:33:07 EST)

Emitted 26 feature signals and wrote both outputs; Binance returned HTTP 451 (geo-restricted) and Bybit 403, so the premiumIndex fell back to OKX (556 rows). The alpha_engine copy is gitignored (expected: `alpha_engine/data/feature_signals.json`), the audit copy was committed (`8c4da838`, 1 file changed, 125 insertions, 142 deletions) and pushed. Note: the log also prints `Failed to save: Unable to reserve cache with key ... another job may be creating this cache.` (concurrent cache write, non-fatal).

### 9 feature-stability-check.yml - run 50744958021 - GREEN_VERIFIED

- `2026-12-21T09:34:39.2443188Z FEATURE STABILITY MONITOR -- Full Analysis`  (=2026-12-21 04:34:39 EST)
- `2026-12-21T09:34:39.2444524Z [feature_stability] Stability: 5 cycles, 8 stable, 2 unstable`  (=2026-12-21 04:34:39 EST)
- `2026-12-21T09:34:39.2449438Z   Dead features to remove:   34`  (=2026-12-21 04:34:39 EST)
- `2026-12-21T09:34:39.2479074Z WARNING: 2 unstable features, 34 removals recommended`  (=2026-12-21 04:34:39 EST)
- `2026-12-21T09:34:39.3417569Z [main 344e0669] feature-stability: weekly analysis 2026-12-21 [skip ci]`  (=2026-12-21 04:34:39 EST)
- `2026-12-21T09:34:39.3418058Z  6 files changed, 222 insertions(+), 194 deletions(-)`  (=2026-12-21 04:34:39 EST)
- `2026-12-21T09:34:44.5724046Z Pushed successfully on attempt 1`  (=2026-12-21 04:34:44 EST)

Weekly feature stability analysis ran: 5 training cycles, 8 stable, 2 unstable features, 1 redundant pair, 34 of 37 features recommended for removal (many `dead for 39 consecutive reports`); committed 6 files (`344e0669`) and pushed. Its stored `latest/REVIEW.md` said PROVISIONAL_GREEN (pending log re-check); this log confirms real work. Content note: report only - the 34 dead features are recommended for removal, not removed.

### 10 forward-benchmark-ledger.yml - run 50764157790 - GREEN_VERIFIED

- `2026-12-21T08:54:53.5101059Z wrote /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/audit_dashboard/data/benchmark_prices.json  (28.8 KB, 1162 bars)`  (=2026-12-21 03:54:53 EST)
- `2026-12-21T08:55:09.4123039Z open: 9  new entries: 3  closes: 2  anomalies: 0`  (=2026-12-21 03:55:09 EST)
- `2026-12-21T08:55:09.8715385Z wrote /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/audit_dashboard/data/forward_clock.json: 4 strategies, 13 ledger rows, 11/152 windows`  (=2026-12-21 03:55:09 EST)
- `2026-12-21T08:55:11.5133333Z [main ede0dfb110b] chore(forward-benchmark): refresh benchmark ledger 2026-12-21  [skip ci]`  (=2026-12-21 03:55:11 EST)
- `2026-12-21T08:55:11.5133822Z  3 files changed, 5127 insertions(+), 6419 deletions(-)`  (=2026-12-21 03:55:11 EST)
- `2026-12-21T08:55:17.1234013Z Pushed successfully on attempt 1`  (=2026-12-21 03:55:17 EST)

Wrote `audit_dashboard/data/benchmark_prices.json` (28.8 KB, 1162 bars: BTC-USD 689, SPY 473), refreshed the forward clock and scored 2092 picks; committed 3 files (`ede0dfb110b`, 5127 insertions / 6419 deletions) and pushed. Its stored `latest/REVIEW.md` said PROVISIONAL_GREEN (pending log re-check); this log confirms real work. Secondary: same broken ~1.7 GB `pip-Linux-752d8daf...-wheel-v1` cache restore - 11,279 `/usr/bin/tar:` error lines, first `2026-12-21T08:54:41.6353379Z /usr/bin/tar: ../../../../.cache: Cannot mkdir: Permission denied`, last `2026-12-21T08:54:42.3770858Z /usr/bin/tar: Exiting with failure status due to previous errors`.

## Defects surfaced (no workflow edits made this tick)

1. **SILENT_FAILURE - `deploy-findcryptopairs-ftp.yml`** (run 50744914851, runner `gx10-arm64-linux-2` = gx10 `~/runner-c`). Green badge, nothing uploaded: `findtorontoevents.ca/findcryptopairs/ deployed (0 HTML, 0 API)` and `***/findcryptopairs/ deployed (0 HTML, 0 API)` while `findcryptopairs/` at the run's head SHA `ed5772c3ee0f4ba7ad10d2c0d6cea2fdd0e50741` holds 6 HTML + 4 PHP + 1 JSON. The verify step only curls live URLs and reports `live on 3/3 pages` from older uploads, so the run is green. 5 of the last 8 scheduled runs uploaded 0 files.
   - **Root cause (measured on gx10 at 2026-12-21 11:09 UTC):** the shared self-hosted runner worktree `~/runner-c/_work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca` is left in non-cone sparse-checkout state: `git config --get core.sparseCheckout` = `true`, `.git/info/sparse-checkout` contains an empty line plus `scripts/schedule_fields.py` and `scripts/gha_cron.py`, `ls` shows only `scripts/`, and `findcryptopairs` did not exist. Those two patterns are written by `.github/workflows/_schedule-fields.yml`, step `Checkout the parser` (`sparse-checkout: scripts/schedule_fields.py / scripts/gha_cron.py`, `sparse-checkout-cone-mode: false`, `fetch-depth: 1`, `filter: blob:none`); that reusable workflow is called by 7 other workflows, and 12 workflow files in total pass a `sparse-checkout:` input to `actions/checkout` while targeting the gx10 pool (`vars.ACTIONS_RUNNER_LABEL` is `gx10`, set 2026-12-17T13:12:13Z). The repo already documents this class of damage in `ci.yml` (lines 212-226), `f821-gate.yml` (lines 75-90) and `protected-path-guard.yml` (lines 80-93), each with a post-checkout recovery step.
   - **Why actions/checkout's own disable does not fix it (reproduced in a throwaway repo with git 2.43.0 on gx10):** when `extensions.worktreeConfig=true` is set (git's `sparse-checkout set` sets it), `actions/checkout@v7`'s `disableSparseCheckout()` runs `git sparse-checkout disable`, which writes `core.sparseCheckout=false` into `.git/config.worktree`; it then runs `git config --local --unset-all extensions.worktreeConfig`, which hides that value, so the stale `core.sparseCheckout = true` in `.git/config` plus the leftover `.git/info/sparse-checkout` re-apply on the following `git checkout --force -B main refs/remotes/origin/main`. Verbatim sandbox output:
     ```
     after sparse job: ls = scripts
     --- emulate actions/checkout disable path
     after disable: ls = a b scripts
     local core.sparseCheckout = true
     worktree core.sparseCheckout = false
     after unset ext: effective core.sparseCheckout = true
     sparse file still: |scripts/schedule_fields.py|scripts/gha_cron.py|
     Reset branch 'main'
     AFTER NORMAL CHECKOUT: ls = scripts
     ```
   - **Fix direction (segment tested in the same sandbox):** after checkout in any job that shares these runners, or at the end of every sparse-checkout job, run `git sparse-checkout disable; git config --local core.sparseCheckout false; git config --local --unset-all extensions.worktreeConfig || true; rm -f .git/info/sparse-checkout`. Sandbox: after that cleanup the next plain checkout kept the full tree, and a following non-cone sparse job followed by a plain checkout also ended with the full tree. In addition, `deploy-findcryptopairs-ftp.yml` should fail closed when `findcryptopairs/*.html` is empty (currently it deploys 0 files and stays green).
2. **Wasted 1.7 GB wheel-cache restore in 3 workflows** (`edge-decay-check.yml` run 50749557512, `etf-forward-tracker.yml` run 50737421937, `forward-benchmark-ledger.yml` run 50764157790). Each logs `Cache hit for: pip-Linux-752d8daf9c47f4c71df35dd8431c763fbeb62f9dc047f8eab44b69f9a6444e65-wheel-v1` (~1.7 GB, `Cache Size: ~1700 MB (1782860102 B)`) and then fails to extract it: 11,279 / 10,963 / 11,279 `/usr/bin/tar:` error lines respectively, first `2026-12-21T07:15:51.1087131Z /usr/bin/tar: ../../../../.cache: Cannot mkdir: Permission denied`, last `/usr/bin/tar: Exiting with failure status due to previous errors`; a later actions/cache step then logs `Cache not found for input keys: pip-Linux-752d8daf...-wheel-v1, ...`. The jobs still succeed, but each pays the cache download and ~11k log lines for nothing.
3. **dynamic-alpha-engine content defects** (run 50760854148): 46 identical lines `[alpha_engine.commodity_kill_switch] Failed to load alpha_engine/data/closed_picks.json: unsupported operand type(s) for +=: 'float' and 'NoneType'` (09:05:42-09:05:46 UTC); 3x sports DB `1045, "Access denied for user 'ejaguiar1_sportsbet'@'20.161.189.75' (using password: YES)"`; `FRED_API_KEY not set` -> macro snapshot `source=YAHOO_FALLBACK regime=NEUTRAL score=0.30`. Scanner still completed (2258.4s) and pushed.

## Score of this batch

9/10 rows have a successful cited run with a verbatim timestamped runtime line and a real side effect (`dna-mutation-cycle`, `dynamic-alpha-engine`, `edge-decay-check`, `edge-stability-daily`, `edge-stability-refresh`, `etf-forward-tracker`, `feature-signals-hourly`, `feature-stability-check`, `forward-benchmark-ledger`). 1 is SILENT_FAILURE (`deploy-findcryptopairs-ftp`, green badge, 0 files uploaded).

## Queue re-check (facts as of this tick, read-only)

- PRs #2082, #2080, #2079, #2078 are **MERGED**; #1824 is **CLOSED** (`gh pr view` this tick).
- Run 48573585478 (`Deploy Rise of the Claw Dashboard`): both defects in that run are already fixed on main (sha `ddf144d8089ccc899b165a87b817f507091fb3ac` of `.github/workflows/deploy-riseoftheclaw.yml`): `permissions: actions: write` (line 41), a `Restore portfolio state for the quality gate` step (lines 123-140), and two `actions/deploy-pages@v5` attempts (lines 770-779, first `continue-on-error`). All 30 of the last 30 schedule runs of `deploy-riseoftheclaw.yml` concluded success (latest 50784671557, 2026-12-21T10:53:33Z). The 3 "State file not found" references in run 48573585478 were non-fatal lines inside the successful `Run Health Checks` step, not the failing step (step 16 `Deploy to GitHub Pages` failed with `No artifacts named "github-pages"`).

## What this tick did NOT do

- No workflow YAML edited, no branch pushed to the application repo, no PR opened.
- Issues #1984, #1972, #1966, #1931, #1917, #1843 not commented on.
- Remaining badge-only backlog entries not reviewed this tick (161 truly uncovered at selection; 10 adjudicated here).
- COMS: note published to topic `notes/2026-12-21/hermes-deepseek-flash-badge-batch-31-0610` with retain=True, qos=1, verified by retained read-back.
