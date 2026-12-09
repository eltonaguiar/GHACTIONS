# State of the corpus — 2026-12-09T21:00Z

One page to read instead of the session. Every number below is measured, and every claim names its basis.

## The corpus

| | |
|---|---|
| rows | **458** (390 active · 45 disabled · 23 not in Actions) |
| GREEN_VERIFIED | **405** (55 of them rubric-grade) |
| BY_DESIGN | 36 |
| NEVER_RAN | 9 |
| SILENT_FAILURE | **6** |
| PROVISIONAL_GREEN | 1 |
| RED | **1** |
| review documents | 440 · **71** quote a log line · **55** meet the rubric |
| dark workflows | **0** of 455 live |
| output chains recorded | 7 of 7 non-green rows |

## What 405 GREEN_VERIFIED actually means

`run succeeded, side effect seen, no masked failure` — reviewed, but **only 55 carry a rubric-grade review** (one
document with verdict + run id + fenced/blockquoted excerpt). The other 350 are reviewed without a cited excerpt.
Every defect verdict is rubric-grade. The page says this in the verdict table; it is the single most important
caveat in the corpus.

## Verdicts changed today, with reasons

| row | was | now | why |
|---|---|---|---|
| `torontoevent-deploy-live-monitor` | RED | GREEN | re-read the run: uploads landed, two endpoints 200, one WARN disclosed |
| `crypto-smart-picks` | SILENT | GREEN | full chain: signal → saved → commit → push |
| `daily-picks-snapshot` | SILENT | GREEN | **it is an HTTP probe**; the bad numbers are the server's |
| `daily-miracle-scan` | SILENT | GREEN | probe; the scan runs server-side in PHP |
| `worldclass-pipeline` | SILENT | GREEN→**SILENT** | promoted on one working POST; a second POST errored under `continue-on-error` — reverted |
| `worldclass-intelligence` | SILENT | SILENT | confirmed: bundle saved runner-local, no artifact/push, `continue-on-error: 18` |
| `meme-scanner-v2` | GREEN | **SILENT** | prints `Data Freshness: CRITICAL`, exits 0; alert step is `if: failure()` |
| `tv-paper-tpsl-watchdog` | GREEN | **BY_DESIGN** | whole output is "watchdog in standby mode", no side effect |
| `battleground-mass-backtest` + `-part2` | SILENT | BY_DESIGN | both `disabled_manually`, no cron |
| `resolver-step7-apply` | NEVER_RAN | BY_DESIGN | `disabled_manually` |
| `deploy-php-snapshot` | — | **RED** (new row) | credential guard refuses a `.sample.php`; the dark gate found it |
| 3 × Q1 rows | Q1 | **Q2** | true failure 4–8%, not the export's 11–15% |

Five of these were wrong in the corpus before today, and every one of them was wrong for the same reason: **the
note described a run conclusion or an assumption instead of quoting a line.**

## Measured facts worth keeping

- **Frequency:** `meme-scanner-v2` is the busiest at **176 expected runs/day**, and GitHub delivered **151** in
  24h (**156/day average = 89%**). *Corrected 21:05Z: this line said "98 in 24h (~56%)" — that was a `per_page=100`
  page cap reported as a delivery count. Across all 346 scheduled workflows the crons ask **3,619 runs/day**; the top
  20 ask 897/day and delivered 874/day = **97%**. Delivery is near-complete, so cutting cron frequency is a real lever,
  not one that throttling swallows.* `tv-paper-tpsl-watchdog` and `crypto-winner-scan` were both cut today (48→24/day, 96→4/day+weekly).
- **Waste:** the published 11,686 "wasted minutes" is **~4,945 (42%)** when measured rates replace the export's
  cancellation-inflated ones.
- **`/audit` freshness at 20:47Z:** payload `generated_at 17:02:37Z` → **3h45m old**, because the 18:10 slot began
  at 20:18 and takes ~1h. Payload is **29 MB**.
- **Profitability:** closed picks N=3,500 mean **−0.311%** (WR 39.6%, t=−4.14); scanner-resolved N=607 mean
  **−0.5%** (WR 40.2%). The one positive claim is the Faber 200d-MA backtest (Sharpe 1.01 vs 0.79, DD −18.8% vs −46.3%).

## Gates (each with a self-test that proves it can fail)

`validate_corpus` · `check_verdict_consistency` · `check_trigger_consistency` · `check_state_parity` ·
`check_dark_workflows` · `check_output_chain` · `check_inline_blocks` · `count_artifacts` · `count_reviews` ·
`bake_page_numbers` · `bake_readme` — all inside `validate-corpus.yml`, all green at HEAD `32947e6f`.

## Open, and what would close it

1. **`audit-dashboard` `48396214860`** in flight since 20:18:53Z (30 min, 12/62 steps, no failures). Closes the
   "18:10 dropped" question — it is a **128-min-late delivery**, not a drop.
2. **`ensemble` duplicate** not reproduced in the 16:21 run (`labels consistent: 89 rows`); the conflict dumper is
   still armed and will print when it recurs.
3. **Rubric coverage**: 350 GREEN rows without a cited excerpt. One document each, per row — no batch edit can do it.
4. **Validator event gap**: 1 push in 15 produced no run while the workflow was active. The 05:41 cron covers it;
   a commits-since-last-success check would make the absence visible.
5. **`tribunal-runtime-gate`** passes while reporting `sleeves count=6 rankable=0 flagged=6`.
6. **`db-freshness-guardian`** uploads a **680-byte** report — a stub and a real report are indistinguishable.

## The rule this session kept re-learning

A number without its population, its window, and its basis is not a number. `failure_pct` without "cancelled
included", a run id without its date, "0 picks" without "from which endpoint", a cron without comments stripped —
each one produced a confident, wrong sentence today.
