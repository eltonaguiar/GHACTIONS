# 2026-12-10T06:30Z — the full meta-strategy pipeline completes; the meme freshness gate reads a field that does not exist

## 1. Meta-Strategy: closed, completed, 21/21

Run **`48483541915`** (event `schedule`, `2026-12-10T05:57:54Z` -> `06:26:33Z`, **28m39s**), `conclusion: success`.

Every step including the ones that had been `skipped` on every prior fire:

| step | before | this run |
|---|---|---|
| Determine run mode | wrong branch | success |
| Run full permutation evaluation | `skipped` always | **success** |
| Train ML meta-learner | `skipped` | **success** |
| Train meta-label filter (Lopez de Prado) | `skipped` | **success** |
| Run autopoietic health check | `skipped` | **success** |
| Run elimination cycle | `skipped` | **success** |
| Update forward test matches | `skipped` | **success** |
| Run unified performance loader | `skipped` | **success** |
| Run evolutionary genome optimization | `skipped` | **success** |
| Run swarm consensus optimization | `skipped` | **success** |
| Run nightmare stress tests | `skipped` | **success** |
| Generate combo dashboard data | `skipped` | **success** |
| Commit results | `skipped` | **success** |

**21 steps success, 0 failed, 0 skipped.** The claim that was open for three cycles is closed by a run id on `main`, not
by the merge that was supposed to make it possible.

**The margin is the next risk:** 28m39s against a 30-minute job ceiling — **81 seconds**. Any added step or slower data
pull will time out the whole pipeline and the commit will not happen.

## 2. `Cross-System Signal Aggregator`: forward-test tracker unmasked

`Forward-test top picks` carried `continue-on-error` plus a trailing always-succeed fallback, so a crashed tracker and a
tracker with nothing to resolve both read as success. It is the ledger that says whether the top picks would have won,
and it runs **48x/day**.

Note the key order in that step: `continue-on-error` sat **after** `run:`, which is why three removal attempts that
scanned only the header above `run:` found nothing.

What the tracker reports (run `48480950921`, and unchanged after the fix in `48485173383`):

```
Total tracked: 309  Active: 9
Won: 59  Lost: 146  Expired: 95
Overall WR: 28.8%
```

**28.8% across 205 decided picks** — the forward test, independent of the closed ledger:

| population | N | win rate |
|---|---|---|
| closed ledger | 3,500 | 39.6% |
| forward test (this tracker) | 205 decided / 309 tracked | **28.8%** |
| buffy paper book | 539 | 36.2% |

Validated on `main`: run `48485173383`, 18 steps, 0 failures, printing the same 309/59/146/95.

## 3. `Meme Coin Scanner v2`: two gates, and a field that has never existed

### 3a. Health Check: a verdict and a crash were both green

`scripts/meme_scanner_monitor.py` exits **1 when it finds issues**, 0 when healthy — a verdict. A traceback also exits 1.
`continue-on-error` plus a trailing always-succeed fallback made all three green.

Fixed by grepping for the `OVERALL STATUS:` line the monitor prints before exiting: absent means it crashed (`::error`,
exit 1); present with rc != 0 means an unhealthy verdict (`::warning`, run stays green — the broken scanner is the
incident, and a red hourly build on top of it is noise). Verified in three stub shapes, then on `main`: run
`48486215208` succeeded and logged `Data freshness issue: Unknown` / `[CRITICAL] Scanner data freshness critical: None`.

### 3b. Print stats: reads `data_freshness`, which the API does not emit

Live endpoint (fetched twice, 06:22Z and 06:29Z):

```
keys: ['avg_pnl','best_trade','last_scan','overall_win_rate','pending','resolved','significance',
       'total_losses','total_scans','total_signals','total_wins','unique_pairs','worst_trade']
data_freshness: None      scanner_version: None
```

Neither key exists. `meme_scanner_fixed.php` (25,502 B) emits **both**; the served `meme_scanner.php` (73,105 B) contains
neither string. Step 2 of the same workflow deploys the fixed file hourly on `29 * * * *` — and after that deploy the
endpoint still returns the old shape.

So the gate read `None`, `None != 'fresh'`, and every run was judged stale on a field that was never there.

### 3c. My own #298 change disconnected the assertion

The `6-59/10 * * * *` -> `7 * * * *` cron rewrite updated every `if:` but left the in-step guard:

```python
if _trigger.startswith('6-59/10'):    # the cron string it replaced
    print('::error:: data_freshness is not fresh ...'); sys.exit(1)
```

After that merge it could never match, so the stale-data error became a warning. A cron string is not a stable
"did this run scan" signal.

### 3d. Fix

- Freshness derived from `last_scan` (which the API does emit) when `data_freshness` is absent: <=90 min fresh, <=180
  stale, else critical — and the log says it was derived.
- The scan-scoped test now keys on the scan step: `id: scan` + `env: SCAN_OUTCOME: ${{ steps.scan.outcome }}`.
- Scan succeeded **and** data stale -> `::error title=scan succeeded but the ledger did not advance::`, exit 1.

Verified under `bash -e` against a canned API: fresh+scan 0, stale+scan **1**, stale+skipped 0. On `main` (run
`48487419637`) the derived line reads `Data Age: 1 min since last_scan ... FRESH`.

### 3e. The scanner itself: partly unexplained

- Dispatch `action=scan` at 06:26 **did** advance the ledger: `total_scans` 130 -> **131**, `last_scan` 21:39 ->
  **06:26:50**, `total_signals` 153 -> **154**.
- Scheduled runs at 04:39, 04:44, 04:51, 04:56, 05:19 all report `Scan meme coins` = **success**, yet `total_scans` stayed
  at 130 across them.

**Open:** why a scheduled scan step concludes success without advancing the counter. Not resolved here.

## 4. My own regression, and the check that was missing

PR #1913 added `env: SCAN_OUTCOME` to a step that already had `env: TRIGGER`. **PyYAML accepts duplicate mapping keys
(last wins)**, so local validation passed — and GitHub rejected the file:

```
could not create workflow dispatch event: HTTP 422: Invalid Argument - failed to parse workflow:
(Line: 222, Col: 7): 'env' is already defined
```

`meme-scanner-v2.yml` was unparseable on `main` for ~13 minutes. Hotfixed in **#1914**; dispatch accepted, and the run
(`48487419637`) is green.

**Parsing is not validation.** New tool `tools/check_yaml_duplicate_keys.py` uses a `Strict` loader that raises on a
repeated key. Negative test: a file with two `env:` blocks exits 1 naming the line. Against the repo: **897 YAML files,
0 with duplicate keys** — so the class did not spread beyond the one file I broke.

## Corpus effect

| | start of cycle | now |
|---|---|---|
| Q7 findings | 3 | **1** |
| blocking violations | 10 | **8** |
| aggregate score | 97.9 | **98.0** |

Remaining Q7: `Daily Miracle DayTrades Scan: Verify miracle dashboard`.
