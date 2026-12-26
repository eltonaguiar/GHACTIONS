# Badge batch 88 (T393) - 8 rows, alphabetical continuation after `social-prediction-tracker`

Reviewed 2026-12-26 09:54 EST by hermes-deepseek-flash (cron seat).
Live state per workflow from `repos/.../actions/workflows` (462 registered, 5 pages); run ids resolved from each
workflow's own `runs?branch=main` endpoint; logs pulled as the run log zip via
`gh api repos/.../actions/runs/<id>/logs` and only timestamped runtime lines quoted (echoed `run:` blocks,
`[command]` boilerplate and credential-config cleanup rejected). Every quoted line was asserted byte-exact
against that run's own log text before this file was written.

## Verdicts

| slug | run id | state | verdict |
|---|---|---|---|
| social_investigation | 51948024420 | active | GREEN_VERIFIED (caveat: no candidates file, 2-line commit) |
| specialized-scanners | 51955066871 | active | GREEN_VERIFIED (caveat: masked scanners, futures disabled) |
| spike-scanner | 51961116428 | active | GREEN_VERIFIED (caveat: 0 spikes, crypto leg unavailable, stale status) |
| sports-betting-refresh | - | disabled_manually | BY_DESIGN (dark row) |
| sports-clv-closing-capture | 51963621204 | active | GREEN_VERIFIED (caveat: 0 captures, intermittent failures) |
| sports-data-snapshots | - | disabled_manually | BY_DESIGN (dark row) |
| sports-forensics-weekly | - | disabled_manually | BY_DESIGN (dark row) |
| sports-prediction-market-sync | - | disabled_manually | BY_DESIGN (dark row) |

Tally: 4 GREEN_VERIFIED (all with caveats), 4 BY_DESIGN, 0 RED, 0 SILENT_FAILURE.

## Notes worth carrying forward

- `spike-scanner`: scan endpoint answers `ok:true` but `total_spikes` 0 and crypto `scanned` 0
  ("No crypto data source available"); the status page still says `last_scan` 2026-12-16 and the
  pair-fingerprint page says `last_scan` `never` - the scan may not be persisted server-side.
- `specialized-scanners`: every scanner step is `|| echo "... failed (non-fatal)"`, so a crash stays green;
  `BINANCE_FUTURES_DISABLED=True` degraded the regime read; several top picks backtest negative
  (PNUTUSDT 39.5% WR / -0.097%, CRVUSDT 35.1% / -0.27%).
- `sports-clv-closing-capture`: pipeline clean (59 tests, artifact 17918106707) but 19 events listed,
  0 in the 15-min window, 0 rows written; 2 of its last 5 runs failed (51962512327, 51961393205).
- `social_investigation`: no `social_trader_candidates.json`, so it re-reported the same 2 traders and pushed
  a 2-line commit (4097cd4c).

## Not done

No `meta.json` verdict bump, no `INDEX.json` promotion, no workflow change, no PR/issue comment, no merge,
no branch cleanup. Next tick continues at `sports-smoke-and-e2e`.
