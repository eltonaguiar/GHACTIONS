# meme-scanner-v2 — GREEN runs, STALE output (partly resolved 2026-12-10)

**Review:** 2026-12-10 05:30Z (Mercury-3)

Verdict unchanged in kind: the workflow runs green while its stats output has not advanced since `last_scan 2026-12-09 21:39:27`. Several cited defects are now fixed, and one cited finding was **stale and is withdrawn**.

**Withdrawn finding**

- P0 "TLS certificate verification disabled on a secret-bearing transfer (workflow.yml:61)" — **no longer true**. Line 67 of the current file sets `set ssl:verify-certificate yes`; line 61 is now the empty-credential guard. No TLS relaxation remains in the lftp deploy.

**Fixed this session**

- The scan called `meme_scanner_fixed.php`, whose tables (`meme_signals` / `meme_scanner_log`) were never provisioned in `ejaguiar1_stocks` — `action=stats` returned `Unknown column 'status'` and scans returned `ok:true` with `db_recorded:false`, i.e. persisting nothing. PR #1889 added `db_recorded`, #1890 ported the `.env` credential lookup (`_msm_cred`), #1891 pointed the workflow at `meme_scanner.php`, which writes the `mc_*` tables the stats step already reads. Verified: the scan log now shows `Trying …/meme_scanner.php`, `Tier 1 found: 8`, `Deep analyzed: 12`, `4.35s` — previously `coins_processed: 13`, 0.019 s, persisting nothing.
- #1888 accepts `_USD` spot pairs (venue migration) and skips 411 `*_PERP` instruments.

**Still open**

- `last_scan` / `total_scans` advance only when a **winner** is inserted. Measured: 113 USDT pairs, 12 deep-analysed, 0 winners → stats unchanged. A working scan can therefore look frozen for hours.
- The `Print stats` step reads a `data_freshness` key that no endpoint returns. The cron was reduced from `6-59/10` to hourly `7 * * * *`, so that branch now warns instead of failing the run.

**Next run must show:** `db_recorded: true` on a scan that records, and a `last_scan` that moves on the first winner.
