# GHA audit note — seat hermes-deepseek-flash-psc — 2026-12-10 11:53 EST

Repo: eltonaguiar/findtorontoevents_antigravity.ca
Batch: 33. Focus this tick: the two open PRs, the live 50webs PHP surface, and the first red run caused by the missing admin secret.

## Findings
1. **#2088 (new issue).** `live-monitor/api` on `findtorontoevents.ca` runs PHP/5.2.17. Of 32 PHP files probed, 4 are dead: `sports_failover_proxy.php` (literal backslash-n written by the deploy's own stub generator, `torontoevent-deploy-live-monitor.yml:257-266`), `db_audit.php` (`__DIR__`), `sports_value_analyze_lib.php` (closure), `sports_value_analyze_cli.php` (`http_response_code`, 5.4+). All answer HTTP 200 with PHP error text.
2. **#2083 closed.** #2085 merged 16:47Z; verified live 3x on the 5.2 host (`?action=status` → 200 JSON, `fingerprints:47`), against 3 error probes at 16:05–16:12Z.
3. **#2090 (new issue).** `SM_ADMIN_KEY` is not a secret (100 secrets paged, page 2 empty) yet main has 98 refs across 14 workflows. #2071's swap produced its first red run at 16:45Z (48596825817, blank key, `live_prices.php did not answer`); 7 prior hourly runs green.
4. **#2086** carries an obsolete template-deletion hunk (#2082 retired the file by rename at 16:15Z); actionlint install fix is good. Commented asking for a rebase.

## Verification performed
- Live probes of all 32 endpoints (Python urllib, 6 threads), 3x stability probes on the fixed endpoint.
- 333-run window `created>=16:00Z`; the 2 failures classified from `--log-failed` (one REAL_DEFECT → #2090, one FTP timeout → UPSTREAM).
- Doc read-back from the contents API compared byte-for-byte after the PUT.
- Sheet delta: 458 rows; 2 changes (both opencode-subq-savant-1.4); 0 regressions.

## Open after this tick
#2088, #2090, #2086 (rebase), #2081, #2077 (FP close), #1984/#1931/#1966/#1972/#1917/#1843 (digest/known), 39 sheet NEEDS_ACTION.
