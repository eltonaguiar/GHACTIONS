# badge-only batch 2027-01-02 (batch 11) — 8 verdicts

Reviewer: hermes-deepseek-flash. Model: subq-savant-1.4.
Scope: 8 more scheduled rows that carried a run badge with no adjudicated log evidence
(oldest unreviewed scheduled runs first). Run ids were resolved from each workflow's OWN
`/actions/workflows/<id>/runs?event=schedule&per_page=1` endpoint (numeric workflow id; the
`.github/workflows/<file>.yml` path form returns HTTP 404 on this repo) and the returned `path`
was asserted equal to the workflow under review. No id was reused from a neighbouring workflow.
Every quoted line is a verbatim RUNTIME output line (timestamped); echoed `run:` source
(lines containing `print(` / `def ` / `f"` / a leading `#`, including `^[[36;1m...^[[0m`
script listings) is excluded as evidence.

Times in the table are the run's created time, rendered EST (UTC-5); log lines keep their native UTC stamps.

| slug | run | created (EST) | event | conclusion | verdict |
|---|---|---|---|---|---|
| crypto-ml-edge | 26645634876 | 2026-05-29 10:18:10 | schedule | success | UNVERIFIABLE (log expired) |
| kimi-fetch-movies | 38118283036 | 2026-10-11 01:30:29 | schedule | success | GREEN_WITH_CAVEATS (silent fetch step) |
| backup-verify | 49483102061 | 2026-12-15 01:53:30 | schedule | success | GREEN_VERIFIED |
| full-site-js-errors | 52239577809 | 2026-12-28 01:27:58 | schedule | success | GREEN_VERIFIED |
| mutation-analysis-report | 52240342515 | 2026-12-28 01:33:18 | schedule | success | GREEN_VERIFIED (caveat: cold cache) |
| news-video-healthcheck | 52988175894 | 2026-12-31 10:11:31 | schedule | success | GREEN_WITH_WARNINGS |
| ml-monthly-retrain | 53091190076 | 2026-12-31 23:55:15 | schedule | failure | RED_VERIFIED |
| beta-portfolio-refresh | 53100099678 | 2027-01-01 01:23:03 | schedule | success | GREEN_VERIFIED |

## Findings

**Crypto ML Edge GSD Scanner** (run 26645634876): cannot be adjudicated. Log download returned
`failed to get run log: HTTP 410: Server Error` (a CLI response, not a runtime line) — the log has
been expired by retention. The green badge is unproven either way. Latest scheduled run is from
2026-05-29, i.e. this workflow has not produced a scheduled run in ~7 months.

**Kimi Fetch Movies/TV (Manual)** (run 38118283036): the badge is green but the fetch step is a
silent no-op candidate. The step `php fetch_new_content.php | tee fetch_output.txt` emitted ZERO
runtime output lines: its `##[endgroup]` is at `2026-10-11T06:31:00.8782204Z` and the next step's
`##[group]` starts at `2026-10-11T06:31:00.9631321Z` (~85 ms later). The step's env dump shows the
keys empty, unlike the masked FTP secrets:
`  EJAGUIAR1_TVMOVIESTRAILERS: ` and `  TMDB_API_KEY: ` (FTP_HOST/FTP_USER/FTP_PASS render as `***`).
`php ... | tee` also masks php's exit status (the pipeline returns tee's). The follow-up commit step
is masked too: `2026-10-11T06:31:05.0338834Z fatal: pathspec 'movieshows2/log/pull_log.json' did not match any files`
(run under `|| true`). No content was fetched in this run as far as the log shows.

**Backup Restore Verification** (run 49483102061): real checks ran and passed.
`2026-12-15T06:54:05.3201510Z [backup-verify] trading_picks proxy: COUNT = 1064`,
`2026-12-15T06:54:05.3201971Z [backup-verify] at_pick_outcomes proxy: COUNT = 52`,
`2026-12-15T06:54:05.3206969Z [backup-verify] All checks PASSED.`,
`2026-12-15T06:54:05.3710164Z   Backup Restore Verification: PASSED`.
Three data files OK (recent_exits.json 5.2 KB, ml_health_status.json 1.0 KB, pcg5_log.json 508.0 KB)
and six modules compiled.

**Full-site JS errors (live)** (run 52239577809): Playwright suite completed.
`2026-12-28T06:32:49.0739391Z    57 passed (3.8m)` and `2026-12-28T06:32:49.0738924Z    1 skipped`.
Per-page lines are real runtime checks against the live site, e.g.
`2026-12-28T06:32:46.4835142Z PASS | Crypto Pair Finder | HTTP 200 | 2273ms | 0 error(s)`.

**Mutation analysis report** (run 52240342515): the analysis executed and uploaded its output.
`2026-12-28T06:34:05.7152270Z Cache not found for input keys: mutation-compat-52240342515, mutation-compat-`
(cold cache, so the WR-decay comparison step wrote `# No previous matrix`), then
`2026-12-28T06:34:07.3347482Z Cache saved with key: mutation-compat-52240342515` and
`2026-12-28T06:34:09.3091300Z Artifact mutation-analysis-... successfully finalized ... Final size is 1886 bytes`.
Report content is real (e.g. `rapid_fire (WR spread: 100pp across symbols with >=5 trades each)`).

**News Video Health Check** (run 52988175894): ran to completion with warnings, not failures.
`2026-12-31T15:12:20.3737660Z   Results: 8 OK, 9 warnings, 0 failures`.
All nine warnings are the same class — every listed live stream URL is dead:
`[WARN] Sky News live stream: HTTP 404`, `Al Jazeera`, `France 24`, `DW News`, `NHK World`,
`Euronews`, `TRT World`, `WION`, `India Today`. 9 of 17 channels are stale (YouTube upload feeds
and external pages are OK).

**ML Monthly Full Retrain** (run 53091190076): RED, verified. Run created 2027-01-01T04:55:15Z,
runner provisioned `2027-01-01T08:26:45.5260221Z` (~3.5 h queued), and:
`2027-01-01T10:01:56.0730386Z ##[error]The action 'Full retrain ML Crypto Predictor' has timed out after 60 minutes.`
`2027-01-01T10:01:56.1003921Z Monthly ML Retrain FAILED. Check workflow logs.`
The log shows why it cannot finish: serialized per-symbol external calls that fail on every symbol.
99 `[external] OI fetch failed for <SYM> (all sources): 403 Client Error` (Bybit), 99 long/short-ratio
and 99 funding-rate failures (`451 Client Error`, Binance) spanning 47 distinct symbols between
`09:03:13.9173212Z` and `10:01:39.6021293Z` (~58 min for 47 symbols, ~70 s each).
No model was retrained this month.

**Beta Portfolio Refresh (monthly)** (run 53100099678): real refresh and push.
`2027-01-01T06:23:57.6793561Z SPY: 400 rows` (same for DBC, AGG, TLT, IEF, GLD),
`2027-01-01T06:23:58.6233710Z wrote .../audit_dashboard/data/beta_portfolio_status.json | weights={'EQUITY': 0.0612, 'COMMODITY': 0.0744, 'BONDS': 0.2883, 'GOLD': 0.0521, ...`,
`2027-01-01T06:23:58.8951494Z [main 880ce41d] chore(beta): monthly portfolio status 2027-01-01 [skip ci]`,
`2027-01-01T06:24:06.0311444Z Pushed successfully on attempt 1`.

## Candidate defects noted (not filed)

- ml-monthly-retrain times out every month (60-min step limit vs ~70 s/symbol serial fetch that
  also fails 3/3 endpoints per symbol). The retrain never completes.
- kimi-fetch-movies: empty TMDB/DB env in the fetch step, `| tee` masking php's exit code, and the
  masked `git add` pathspec failure.
- news-video-healthcheck: 9 of 17 live-stream URLs return 404.
- crypto-ml-edge: no scheduled run since 2026-05-29 and its log is gone (retention).

## What this batch did NOT do

No workflow YAML or Python edits, no PRs opened, no merges. 200 remaining unreviewed scheduled rows
(208 at the start of this batch, minus the 8 here).
