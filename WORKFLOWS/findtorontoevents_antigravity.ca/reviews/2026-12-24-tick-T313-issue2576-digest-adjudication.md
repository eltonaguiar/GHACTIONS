# Issue #2576 — CI failure digest adjudicated, all 4 entries, from runtime logs

- Tick: T313
- Date: 2026-12-24 (EST) / 2026-12-24T09:1xZ
- Repo: eltonaguiar/findtorontoevents_antigravity.ca
- Issue: #2576 `[CI] GitHub Actions failure digest` (auto-edited hourly by `.github/workflows/gha-failure-digest.yml`)
- Comment posted: https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/issues/2576#issuecomment-8027754124
- Digest snapshot adjudicated: body regenerated `2026-12-24T08:40:13+00:00`, 1000 runs / 243 workflows

Open queue at tick start: **0 open PRs, 1 open issue (#2576)**. The whole prompt queue
(#2082/#2080/#2079/#2078/#1824, issues #1984/#1972/#1966/#1931/#1917/#1843) is gone; #2587 merged.

## Method

Every verdict below comes from `gh run view <id> --log` on that workflow's own run id, with the
timestamped runtime line quoted. Badge colours were treated as claims, not evidence.

## Verdicts

| # | Entry | Digest | Verdict | Run |
|---|---|---|---|---|
| 1 | Signal Quality Monitor | failure | **RESOLVED** — green and producing a real report | 51552273342 |
| 2 | Analyst Tracker | cancelled (+ log 404) | **false green** — 0 predictions extracted, exit 0 | 51544390721 |
| 3 | Auto-Shutdown Source Monitor | failure | **red by design** (#2582) + metric does not discriminate | 51543867993 |
| 4 | DB Sync → torontoevent.net | cancelled | **still broken** — killed by `timeout-minutes: 45`, 0/8 DBs | 51532448291 |

### 1. Signal Quality Monitor — RESOLVED

Fix: PR #2591 (`feff35250`, merged 2026-12-24T09:07:20Z) pulls the producer's `forward-tracking-db`
artifact from `forward-tracking-v2.yml`. Run `51552273342` (`workflow_dispatch`, sha `2fe2c2dbb`, 09:08:27Z):

```
2026-12-24T09:09:47.3824738Z -rw-r--r-- 1 runner runner 61440 Dec 24 09:09 forward_tracking.db
2026-12-24T09:10:12.5938299Z forward_tracking.db already present in the checkout; using it.
2026-12-24T09:10:12.6603036Z === Signal Quality Report ===
2026-12-24T09:10:12.6610409Z   "total": 14,
2026-12-24T09:10:12.6610760Z   "win_rate": 0.5714,
2026-12-24T09:10:13.2630716Z  create mode 100644 reports/quality/quality_report_20261224_0910.json
```

Prior reds `51549228299` (08:49Z) and `51544419092` (08:20Z) were the fail-loud message working:
`##[error]forward_tracking.db is absent: ... exit 1`. Before 2026-12-24 the same workflow was a bare
`exit(0)` on a missing input — hours of green with `reports/quality` never committed.

Report content (`reports/quality/latest.json`): `total 14` (8 tp_hit / 6 sl_hit), `win_rate 0.5714`,
`resolution_rate 1.0`, `alerts: []`; open rows `alpha_engine 59`, `genome_mutations 73`, `kimi 17`,
`dna_genome 10` with `kimi`/`dna_genome` resolving zero in the window.

### 2. Analyst Tracker — false green

Run `51544390721` (`success`, 2026-12-24T08:20:30Z):

```
2026-12-24T08:28:40.8658048Z [analyst_scraper] Seeded 51 analysts into database
2026-12-24T08:28:40.8707235Z [analyst_scraper] Total: 0 analyst predictions extracted
2026-12-24T08:28:40.8717924Z   Reddit JSON API error for r/BitcoinMarkets: 403 Client Error: Blocked for url: https://www.reddit.com/r/BitcoinMarkets/new/.json?limit=50
2026-12-24T08:28:40.8719512Z   Pushshift error for r/BitcoinMarkets: HTTPSConnectionPool(host='api.pullpush.io', port=443): Read timed out. (read timeout=20)
```

Six symbols scanned, 0 rows written, exit 0. All six subs 403 (`r/BitcoinMarkets`, `r/CryptoMarkets`,
`r/CryptoCurrency`, `r/ethtrader`, `r/binance`, `r/CryptoTrading`); `api.pullpush.io` times out. No working
source, no failure signal.

Digest bug found alongside: the entry's `fetch error ... jobs/159181856500/logs ... HTTP 404` is a request for
the job logs of a **cancelled** run, which the API does not serve. Cancelled runs should be reported as
cancelled, not as log-fetch failures.

### 3. Auto-Shutdown Source Monitor — red by design since #2582

`3d97fadec` (PR #2582, 2026-12-24T07:20Z) made `HARD_STOP` exit 1; previously it only warned, which is why the
four prior daily runs (51284734348, 51008803307, 50759094361) were red for a different reason and this one is red
for the intended one. Run `51543867993`:

```
2026-12-24T08:53:51.4201960Z Problems: 38
2026-12-24T08:53:51.4316407Z ##[error]HARD_STOP sources detected - review the monitor output above
```

Monitor-quality findings (not CI defects):

- **28 of 38 systems are `[HARD_STOP]`** — a 74% flag rate has no discriminating power.
- Drawdown trigger `drawdown=N% of cumulative profits > 20%` is **unbounded**: `50338%` (`alpha_engine_fast`),
  `6578%` (`ml_bg_system_f`), `2661%`, `2310%`, `2027%`, `1494%`, `1211%`, `1002%`; **23 of 28 values exceed 100%**,
  i.e. the denominator (cumulative profits) is near zero.
- It fires on healthy-looking systems: `kimi_signal_tracking WR=65% last10_WR=70% Sharpe=2.82` at `drawdown=70%`,
  `battleground_luxalgo WR=61% Sharpe=4.17` at `36%`.

Same class as the `highwater_state` defect on #2587 (10/10 rows firing). Needs a denominator floor.

### 4. DB Sync → torontoevent.net — timeout, not concurrency

`cancel-in-progress: false`, so no competing run. `timeout-minutes: 45` kills the export step. Run `51532448291`:

```
07:05:01                     run started
2026-12-24T07:05:10.7835019Z  Exporting databases from findtorontoevents.ca (one at a time)...
2026-12-24T07:50:15.5347166Z ##[error]The operation was canceled.      <- 45m14s
2026-12-24T07:50:18.5033948Z  Cleanup complete
```

Between those lines: no `Exporting <db>...`, no `N table(s)`, no `Total exported: N/8`. Yesterday identical —
`51272243551`: `2026-12-23T07:05:21Z` → `2026-12-23T07:50:23Z` (45m02s), same empty span, cancelled.

Honest limit: the export heredoc runs python without `PYTHONUNBUFFERED`, so progress prints are buffered; the
silence proves non-completion, not the stall point. Fix is two-part: `PYTHONUNBUFFERED: 1` plus a timeout that
the body can actually meet, then measure the per-table rate from a dispatch run.

## What this tick did NOT do

- Did not touch any workflow YAML, secret, or branch for these four (only #2591, merged by another seat, is the
  fix for entry 1).
- Did not open PRs for entries 2/3/4 — each needs its own verified change (source replacement or non-zero exit,
  drawdown denominator floor, unbuffered + timeout), not a blanket edit.
- Did not merge or review any PR (none open).
- Did not re-scan secrets (#1917 stays open as a silent-failure defect per owner directive).
- Did not close #2576: the digest is a recurring monitor issue, and 2 of 4 entries still need code fixes.

## Definition-of-done check

Issue comment carrying measured numbers, with run ids and verbatim timestamped lines: **yes** (#2576,
comment 8027754124, read back off the API with 11/11 asserted strings present).
