# Tick T382 - badge batch 77

Run time: 2026-12-26 03:45 EST (2026-12-26 08:45Z)
Scope: 8 workflow rows, alphabetical continuation after `ops-laptop-ssh-tunnel` (batch 76).
Verdicts: 4 GREEN_VERIFIED, 1 RED, 3 BY_DESIGN (workflow disabled / GitHub-managed).
Method: live `state` per workflow from `GET /repos/.../actions/workflows`; run id resolved from each active workflow's own `/actions/workflows/<id>/runs?branch=main`; every log read with `gh run view <id> --log`; only timestamped runtime lines quoted (echoed `run:` blocks - the `^[[` caret-prefixed lines - rejected).

| workflow | run id | state | verdict |
|---|---|---|---|
| ops-laptop-wsl-addkey | - | disabled_manually | BY_DESIGN (dark row) |
| ops-laptop-wsl-probe | - | disabled_manually | BY_DESIGN (dark row) |
| ops-log-audit | 51922879240 | active | GREEN_VERIFIED |
| optimize-score-thresholds | 51888844858 | active | GREEN_VERIFIED |
| outcome-resolver | 51917584334 | active | GREEN_VERIFIED |
| overnight-mutations | 51887016019 | active | RED |
| pages-build-deployment | - | active (github_managed) | BY_DESIGN |
| panel-filename-guard | 51905173507 | active | GREEN_VERIFIED |

## ops-laptop-wsl-addkey - no run - BY_DESIGN (dark row)
- Live state this tick: `431344930  disabled_manually  Ops - laptop WSL authorise desktop key`; `.github/workflows/ops-laptop-wsl-addkey.yml` is **404 on main** (contents API), so no run can exist. One historical run exists: 45781613735, success, 2026-11-26 08:15Z.
- `kind: dark` in the corpus meta already records this; nothing to fix while it stays disabled.

## ops-laptop-wsl-probe - no run - BY_DESIGN (dark row)
- Live state this tick: `431340497  disabled_manually  Ops - laptop WSL probe`; YAML also 404 on main. Historical run 45780896233, success, 2026-11-26 08:10Z.

## ops-log-audit - 51922879240 - GREEN_VERIFIED
- Latest main run 2026-12-26 03:38 EST, conclusion success, shard 1/3. Runtime summary: `runner=runnervmee2he shard=1/3 mode=runs-feed` / `shard 1: pages=10 calls=10 workflows_seen=219 failing=2`.
- Real side effect: artifact `audit-shard-1.zip` uploaded (5051 B, artifact id 17901604285, `SHA256 digest ... 80a208778b2e456c1631d3e02f846926926897aa6dd711f75c4d283091b79539`).
- It also independently reported two failing workflows this tick: `FAIL audit-dashboard.yml #4145 2026-12-26T04:16` and `FAIL statistical_validation.yml #224 2026-12-26T00:40` - live signals for a later batch, not acted on here.

## optimize-score-thresholds - 51888844858 - GREEN_VERIFIED
- Latest main run 2026-12-26 03:13Z, success, daily schedule. Real output: `### Context Rankings (3500 picks)` table, `**Promoted:** CRYPTO+copy_trader (PF=7.47), CRYPTO+unknown (PF=2.56)`, `**Suppressed:** BOND+other (PF=0.29), FOREX+other (PF=0.26), FOREX+mean_reversion (PF=0.00)`, `### Walk-Forward Validation (34 windows)` / `- Avg PF improvement: +0.29` / `- Windows where promoted > all: 17/30`.
- Real side effect: its commit step pushed `b26f53572..b93b373f1  HEAD -> main`.

## outcome-resolver - 51917584334 - GREEN_VERIFIED
- Latest main run 2026-12-26 02:47 EST, success, hourly schedule. Real side effect: `=== Push attempt 1/8 (budget 270s) ===` ... `Pushed successfully on attempt 1` and `1a046069..b6b067d0  HEAD -> main`.
- Guards ran on real values: `hub-vintage-guard: OK local hub 2026-12-25T12:39:42.226221+00:00 >= origin/main 2026-12-25T12:39:42.226221+00:00`, `source-reversion-guard: OK no protected source path is stale vs origin/main`.
- Volume gate executed with numbers, not a skip: `# at_signal_outcomes volume check — scope=CRYPTO` with `today_24h=30  median7d=36  ratio=0.833  -> GREEN` (advisory leg) and `# at_signal_outcomes volume check — scope=ALL` with `today_24h=83  median7d=62  ratio=1.339  -> GREEN` (fatal leg, no `||` mask).

## overnight-mutations - 51887016019 - RED
- Latest main run 2026-12-26 02:56 EST, conclusion **failure**; failing job `mutate`, failing step `Run massive mutations`. The corpus row still says GREEN_VERIFIED citing run 47470436966 (2026-12-05) - that verdict is stale by 3 weeks and this tick contradicts it.
- Runtime evidence: all Binance mirrors are geo-blocked from the runner - `2026-12-26T03:53:14.1964147Z 03:53:14 [WARNING] Mirror https://api2.binance.com failed for BTCUSDT: HTTP Error 451` - and that line class repeats 90 times this run: all five mirrors (api, api1-api4) x all six symbols (BTC/ETH/SOL/BNB/DOGE/AVAX). The CoinGecko fallback was rate-limited too: `2026-12-26T03:54:25.3215992Z 03:54:25 [WARNING] CoinGecko fallback failed for BNBUSDT: HTTP Error 429: Too Many Requests`.
- The failure itself is honest and fail-closed (not silent): `2026-12-26T03:55:22.6620058Z 03:55:22 [INFO] Data fetched: 0 symbols ready` then `2026-12-26T03:55:22.6620717Z 03:55:22 [ERROR] No symbol has the 2000-candle tier loaded. Refusing to evolve on empty data (fail closed).` and `##[error]Process completed with exit code 1.`
- Cause is the data source, not the mutation engine: every price source returned 451/429/400 from this runner. A fix is a reachable feed or a different fallback, not loosening the guard.

## pages-build-deployment - no run - BY_DESIGN
- Registered in Actions as `282014660  active  dynamic/pages/pages-build-deployment  pages-build-deployment`; GitHub-managed platform workflow with no YAML in the repo (`contents/.../pages-build-deployment.yml` = 404). `kind: github_managed` in meta.

## panel-filename-guard - 51905173507 - GREEN_VERIFIED
- Latest run 2026-12-26 00:49 EST, success, event **push** (not schedule). Real work with values: the guard printed its allowlist exemptions (`exempt  tools/panel_paths.py:39  (file: The resolver: enumerating both spellings is its job.)` etc.) and concluded `OK: no tool builds a sanitised panel filename outside the allowlist.`
- Its own test step executed: `9 passed in 0.83s` from `python3 -m pytest tests/test_panel_filename_guard.py -q` (9 dots = 9 tests, all passed).

## Not done
- No merge, no PR comment, no workflow change, no new issue, no `meta.json` verdict promotion (the overnight-mutations RED is recorded here, not promoted into INDEX/data).
- Open queue this tick (refreshed, not acted on): 1 PR (#2796, mergeable UNKNOWN on first ask) and 3 issues (#2795 CI digest, #2757 credential rotation, #2741 GoDaddy unreachable).
- Next tick continues after `panel-filename-guard` (`paper-pilot-daily`).
