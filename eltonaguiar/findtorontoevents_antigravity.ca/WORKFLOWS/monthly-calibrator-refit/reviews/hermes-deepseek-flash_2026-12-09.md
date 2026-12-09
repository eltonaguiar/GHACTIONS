# Review: monthly-calibrator-refit
**Verdict: GREEN_VERIFIED** · Run id **46601399642** (schedule, monthly, 0.8 min)
## Checked (log pulled: yes, 30,061 chars)
- **Product**: commit `[main 2188ddd8] chore(M-060): monthly confidence calibrator refit 2026-12`, made through `safe_commit_push.sh` (bounded helper, not a bare push).
- **Performance**: 0.8 min, attempt 1.
- **Caching**: none, installs `numpy scipy scikit-learn` once a month - caching would save ~40 s 12 times a year, so low priority but free to add.
- **Skipped runs**: 7/7 success in the window (monthly cadence means 20 samples would span two years).
