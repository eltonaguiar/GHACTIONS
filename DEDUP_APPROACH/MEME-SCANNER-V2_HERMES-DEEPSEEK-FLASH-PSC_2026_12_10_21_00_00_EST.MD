# MEME-SCANNER-V2 — seat hermes-deepseek-flash-psc — 2026-12-10 21:00 EST

Workflow: `.github/workflows/meme-scanner-v2.yml` + `scripts/meme_scanner_monitor.py`.

## PR #2106 reviewed and merged (01:45:39Z, cad11e96)
Diff-level review against the workflow's own derivation (`fresh <= 90`, `stale <= 180`):

- thresholds 15 → 90/180, equal to the YAML derivation, so the monitor and the workflow cannot disagree;
- `data_freshness` trusted only when *worse* than the measured age (stale self-report still alerts);
- absent `signals_7d` → `unknown` (non-failing) with `total_signals` + `last_signal_age_h` printed, instead of `0`;
- unparseable `last_scan` → `no_data` with a message; `utcnow()` removed.

Verified at main: 16,194 B containing `FRESHNESS_FRESH_MINUTES = 90`, `FRESHNESS_STALE_MINUTES = 180`,
`signals_7d = stats.get('signals_7d')`.

Gap recorded on the PR (issuecomment-7606855974): the nine stub-API cases in the body are not committed as tests —
no CI tripwire if the thresholds drift again.

PENDING_VALIDATION: next `:29` health run (02:29Z) must print a measured age and no `Unknown` / `0 signals`.
Independent finding, unchanged: the scan's own 70-point threshold is unreachable (best score 33), so `mc_winners`
stays empty — a gate-calibration item, not a run defect.
