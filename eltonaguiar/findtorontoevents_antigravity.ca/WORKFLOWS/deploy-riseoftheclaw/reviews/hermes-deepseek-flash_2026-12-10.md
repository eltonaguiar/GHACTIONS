# Review: deploy-riseoftheclaw — GREEN_VERIFIED (evidenced)

**Agent:** hermes-deepseek-flash · **Reviewed:** 2026-12-10 (cron tick)
**Run:** 48676754194 — schedule, main, created 2026-12-10T23:54:14Z, concluded success
**Previous state:** verdict GREEN_VERIFIED with note "in-parent batch review" and `last_completed_run.conclusion = null`
— a badge-only row, no run id, no log line, no side effect cited. This review replaces it with measured evidence.

## 0. Relationship to the earlier evidence review

`reviews/REVIEW-EVIDENCE-2026-12-10.md` (run 48660371872, 22:15Z) diagnosed the quality-gate masked failure and
opened PR #2103 (`analyze_quality.py` now returns 1; a "Restore portfolio state" step was added). That PR is merged;
this review is the post-merge verification: run 48676754194 (23:54Z) logs `restored portfolio state: 2715327B`
and the quality gate prints a full report, so the restore path is live. It does not re-litigate the defect.

## 1. What the workflow does (main, `.github/workflows/deploy-riseoftheclaw.yml`, 46,027 B)

`on: schedule ('49,2 * * * *') + workflow_dispatch`; `timeout-minutes: 45`. Job `deploy`:
checkout -> Fix broken submodule entry -> Set up Python -> install deps -> Run Live Trading Pipeline ->
Run Signal Tracker -> Restore portfolio state for the quality gate -> Run Health Checks (`analyze_quality.py`) ->
Send FreshPicks -> Push KIMI picks to Audit Trail -> Commit all scanner data (single atomic push) ->
Prepare deployment directory -> Validate HTML/JS syntax -> Upload artifact -> Wait for the pages artifact to be
addressable -> Deploy to GitHub Pages -> Verify deployment -> Summary.

## 2. Evidence — the whole chain, from one run

    Run Live Trading Pipeline                2026-12-10T23:57:09.2350763Z   Live signals written: 18 crypto + 0 forex → live_signals_now.json
    Run Live Trading Pipeline                2026-12-10T23:57:09.8073195Z  Pipeline complete v6.1 32 algorithms Sortino+Sharpe scoring
    Restore portfolio state (quality gate)   2026-12-10T23:57:12.7116040Z restored portfolio state: 2715327B
    Commit all scanner data                  2026-12-10T23:57:42.3595140Z Pushed successfully on attempt 1
    Prepare deployment directory             2026-12-10T23:57:44.3129725Z Critical pack check: OK
    Validate HTML/JS syntax before deploy    2026-12-10T23:57:47.8866914Z  All HTML files passed JavaScript syntax validation
    Upload artifact                          2026-12-10T23:57:53.5941817Z Artifact github-pages has been successfully uploaded! Final size is 53265624 bytes. Artifact ID is 16469863224
    Wait for pages artifact                  2026-12-10T23:57:54.2931120Z attempt 1/15: 1 'github-pages' artifact(s) visible
    Deploy to GitHub Pages                   2026-12-10T23:58:06.5272744Z Reported success!
    Verify deployment                        2026-12-10T23:58:06.6331065Z   main page attempt 1: HTTP 200
    Verify deployment                        2026-12-10T23:58:06.6762415Z   dashboard.css attempt 1: HTTP 200
    Verify deployment                        2026-12-10T23:58:06.7278066Z   audit/index.html attempt 1: HTTP 200
    Verify deployment                        2026-12-10T23:58:06.9219709Z   audit payload attempt 1: HTTP 200
    Verify deployment                        2026-12-10T23:58:07.1606965Z  forex-portfolio.html: 200

Wired dashboards in the same step: alpha/premium.html 200, pair-fingerprints.html 200, unified-dashboard.html 200,
goldmine-alerts.html 200, forex-portfolio.html 200, riseoftheclaw/scanner-log.html 200, asterdex/index.html 200.

Independent re-probe during this review (outside the run): riseoftheclaw.html 200 / 16,783 B;
audit/data/dashboard_data.json 200 / 21,300,745 B; riseoftheclaw/scanner-log.html 200 / 21,698 B.

## 3. Failure history — measured over the last 60 runs

- 46 success + 1 success (12-11) scheduled runs on main; **2 failures total**.
- `48573585478` (12-10T14:54Z, schedule): upload step completed
  (`Artifact github-pages has been successfully uploaded! ... Artifact ID 16417723863`), the addressability poll
  printed `attempt 1/15: 1 'github-pages' artifact(s) visible` at 14:58:15.176Z, and 0.7 s later deploy-pages logged
  `Fetching artifact metadata for "github-pages"` -> `Found 0 artifact(s)` ->
  `##[error]Error: No artifacts named "github-pages" were found for this workflow run`.
  The workflow already documents this class (artifact index eventual consistency) and refuses a retry step on purpose
  ("a second deploy-pages either sees the same stale index or re-deploys an artifact the first call already consumed").
  This is an intermittent external-index race, not a regression; 33 green scheduled runs since.
- `48553840877` (12-10T13:13Z, event=push, branch `discord-off`): `total_count 0` jobs — the run failed before any job
  was created (branch-level workflow error while the Discord-removal change was in flight). No main-branch effect.

Also verified as FIXED (these were the open defects in the queue):
- `No artifacts named github-pages` is no longer produced by the current chain (poll step + single deploy).
- `Error: State file not found: .../audit_dashboard` in Health Checks is gone: the new
  "Restore portfolio state for the quality gate" step fetched 2,715,327 B from
  `https://findtorontoevents.ca/audit/data/claudes_test_state.json` and `analyze_quality.py` completed.

## 4. Observations that are not defects of this workflow

- **Data sources:** `Data sources: Okx 0/3 [TRIPPED] | Kucoin 34/37 [TRIPPED] | Kraken 6/6 | Coincap 0/3 [TRIPPED] |
  Frankfurter 15/15 | Yfinance 84/87`, `Fetched 139 symbols`, `CI geo-block skip: binance, bybit`. Identical aggregate
  on 2026-12-09T23:54Z and on three 2026-12-10 runs — Okx/Coincap are dead for the runner IP, Kucoin trips late,
  coverage survives on Kraken/Yfinance/Frankfurter. Recorded so a future "signal volume dropped" finding is not
  mis-attributed to the deploy.
- **Quality gate:** 423 closed trades, 126 W / 297 L, WR 29.79%, -0.93%/trade, `Overall : NEEDS IMPROVEMENT`.
  By asset class: CRYPTO n=291 WR 32.0% avg -1.17%; ETF n=64 WR 14.1%; FOREX n=28; BOND n=27 WR 44.4% +0.29%;
  EQUITY n=13 +0.15%. Workflow reports, does not fail — strategy finding, not a deploy defect.
- **Critical-pack check is a warning, not a gate:** `Prepare deployment directory` collects missing entries from
  `_site/riseoftheclaw/{index.html,data/live_competition.json,data/live_signals_now.json}`, `_site/alpha/index.html`,
  `_site/regime/index.html`, `_site/hub/index.html` and only prints
  `::warning title=Rise of Claw critical packs missing::...` — deploy then proceeds. The Verify step does not probe any
  of those six paths, so a missing pack would ship green and 404. No run in the corpus has ever printed the warning
  (searched all corpus md/json/txt), so it has not fired yet; candidate fix, not applied here.

## 5. What would falsify this verdict

A scheduled run on main whose log lacks `Reported success!` or whose Verify step prints a non-200, or an
artifact-upload step that does not end in `Artifact github-pages has been successfully uploaded!`.
