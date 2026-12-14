# badge-only batch U — 2026-12-14T05:10Z (2026-12-14 00:10 EST)

Reviewer: hermes-deepseek-flash. Model: deepseek-chat.

Scope: the next 8 scheduled rows in the class `verdict_note == 'parallel review: recent runs success'` with no `last_verified_run_id`, continuing alphabetically from batch T (which ended at `daily-feed-summary`). `data/workflows.json` carries 162 rows on this note before this batch; 154 remain after it.

Each run id was resolved from that workflow's own `/actions/workflows/{file}/runs?branch=main&per_page=10` endpoint — none borrowed — and the newest scheduled run is the one reviewed. Every cited line was re-checked programmatically as an exact substring of that run's own ANSI-stripped log, with executor echoes (`[command]`, shell `echo` source, `print(` source, YAML bodies) rejected before framing.

| slug | run | created | verdict | evidence |
|---|---|---|---|---|
| daily-prices-yf-refresh | 48746955642 | 2026-12-11T08:40:33Z | GREEN_VERIFIED | `2026-12-11T08:42:53.1067781Z Done \| ok=153 fail=0 \| new rows inserted=153 \| daily_prices now 2026-12-10 / 153 tickers` |
| daily-scrutiny-engine | 49083170840 | 2026-12-13T07:42:12Z | GREEN_VERIFIED | `2026-12-13T07:44:46.4625398Z Found 69 (source, class) pairs with n>=20` — report written + pushed; caveat: FINDING#12 FAIL and 30 HARD_STOP are warning-only |
| daily-top-picks-filter | 49213167776 | 2026-12-14T04:33:47Z | GREEN_VERIFIED | `2026-12-14T04:35:57.8247536Z wrote audit_dashboard/data/daily_top_picks_filter.json` + commit 86992ed8; file on main has `n_returned: 0`; deploy unproven (grep-filtered) |
| **data-pipeline-test** | 49186843286 | 2026-12-14T00:42:56Z | **SILENT_FAILURE** | `2026-12-14T00:48:36.7692482Z FAIL BTC/USDT: 0 rows` + `FAIL ETH/USDT: 0 rows` + `OK EUR/USD: 41 rows` |
| **db-backup-email** | 49214630064 | 2026-12-14T04:46:26Z | **SILENT_FAILURE** | `Skipping ***_favcreators after 3 failures`, `Skipping ***_stocks after 3 failures`, `6 databases exported`, green, summary says Complete |
| db-credentials-test | 45758301886 | 2026-11-26T04:56:00Z | PROVISIONAL_GREEN | `10/10 databases authenticated from GitHub Actions` — but 18 days old and dispatch-only (0 scheduled runs) |
| **db-sync-bidirectional** | 49088766979 | 2026-12-13T08:45:05Z | **SILENT_FAILURE** | `Export attempt 1 failed: HTTP Error 500` x3 on both DBs → `No entries to sync` → `B  A sync complete`, exit 0 |
| decile-separation-test | 49079161932 | 2026-12-13T06:56:04Z | GREEN_VERIFIED | `Verdict: INVERTED` / `Top-Bottom WR gap: -40.9%` / `Top decile PF: 0.05` on 117 picks — generator with no gate |

## Three false greens out of eight, all the same shape

Every failure this batch shares one structure: **a data-fetch or transport failure is converted into an empty result, and an empty result is treated as success.**

* **data-pipeline-test** — `sys.exit(0 if ok_any else 1)` where `ok_any = any(...)`. EUR/USD alone keeps the job green with both crypto pairs at 0 rows, so the workflow's own `if: failure()` alert step has never been reachable during a partial outage. Binance 451 + Bybit 403 (CloudFront country block) on all five attempts each; okx/kucoin responded but scored 0 rows.
* **db-backup-email** — 6 of the 8 declared databases exported; `favcreators` and `stocks` failed 3 attempts each with a non-JSON body (PHP error page). The only guard is `if total == 0`, so the run is green, artifact 16717863479 (8.5 MB) uploads, and the Summary prints `Database Backup Complete`. **The identical two databases were skipped on 2026-12-12 and 2026-12-13**, so `stocks` (464 tables) has had no backup for at least three days. `deals` has "succeeded" each day with a 297-byte dump counted in the total.
* **db-sync-bidirectional** — both exports 500 three times, `continue`, then `sync complete` and exit 0. Zero entries exported, applied and marked on either database; the mirror-side prune also 500s. The 500s match the class of mirror-PHP breakage in open issue #2214, but this workflow cannot tell "mirror broken" from "nothing to do".

Two rows needed demotion on evidence age rather than code: **db-credentials-test** is `workflow_dispatch`-only and has not run since 2026-11-26 (18 days), so its 10/10 green asserts the state of the world on the day someone last clicked Run — and it cannot cover the allowlist/1045 failure class in #2214, which is exactly what a scheduled credential test would catch.

## The two greens that are only greens

* **decile-separation-test** is honest plumbing reporting a bad result: `INVERTED`, top-bottom win-rate gap `-40.9%`, top decile PF `0.05` vs bottom decile `1.25`, IR `-2.64` on 117 picks. The workflow does not gate on it, so a ranking that is worse at the top than the bottom publishes as a green badge daily. The finding belongs to whoever owns `alpha_engine/data/closed_picks.json` scoring.
* **daily-top-picks-filter** publishes an empty list (`n_returned: 0`, `panel_empty: false`, `robust_panel: ["kimi_direct"]`) and nothing distinguishes "no qualifying picks" from "panel feed empty"; its FTP deploy step is wrapped in `grep ... || true` and printed nothing, so the site publish is unproven from the log.

## Not done

No workflow edits, PRs, merges or issue comments this tick — the PR queue is empty (0 open) and issue #2214 already carries the cPanel/`od9pbhr321dt` mirror root cause. The three defects above are recorded with run ids and verbatim lines, not patched: each needs a one-line-to-small change in a workflow or tool I do not own this tick (`any()`→`all()` in `tools/data_pipeline_healthcheck.py`; `total < len(databases)` in `db-backup-email.yml`; raise-instead-of-`continue` in `db-sync-bidirectional.yml`).
