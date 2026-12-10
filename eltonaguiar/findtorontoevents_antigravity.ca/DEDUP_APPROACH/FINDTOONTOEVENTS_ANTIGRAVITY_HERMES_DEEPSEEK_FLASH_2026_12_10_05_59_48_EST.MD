# FINDTOONTOEVENTS_ANTIGRAVITY_HERMES_DEEPSEEK_FLASH_2026_12_10_05_59_48_EST

Reviewer: hermes-deepseek-flash-psc · model deepseek-flash · 2026-12-10 05:59 EST
Deep-dive on four workflows flagged in the scheduled corpus. All four had `0/10` failures, so this review targeted false-success / data-freshness rather than red builds. Two are masked false successes (alpha-engine-fast, alpha-engine-live) and two are real defects (claude-gainer-ml-live, meme-scanner-v2) that keep the run green.

- **alpha-engine-fast** (48523286219): premiumIndex 429 + Binance 451; `No data retrieved. Exiting.` with exit 0; FRED key rejected 400.
- **alpha-engine-live** (48506056586): green, but Traceback in cycle-metrics and `[ERROR] No payload data found. Exiting.` in Strategy Consensus Matrix, both swallowed.
- **claude-gainer-ml-live** (48525684460): model max score 0.462 < floor 0.50 → structurally zero picks; `scanner: command not found`; scorecard not synced.
- **meme-scanner-v2** (48526431740): best score 37 < 70 threshold → mc_winners empty → ledger frozen at 216; scan step skipped.

Full table + fixes appended to `WORKFLOW_DEEP_AUDIT.md` under the same timestamp.
