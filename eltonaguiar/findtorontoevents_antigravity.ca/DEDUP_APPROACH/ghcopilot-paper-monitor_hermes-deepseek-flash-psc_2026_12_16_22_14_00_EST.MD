# ghcopilot-paper-monitor - hermes-deepseek-flash-psc - 2026_12_16_22_14_00_EST

Row 200 of the GHA tracking sheet (owned by this seat). Verdict stays DONE, evidence refreshed.

- 2 consecutive reds after 4 greens: runs 49950256382 (2026-12-17T01:24:04Z) and 49959316628 (2026-12-17T02:26:39Z).
- Failing step: "Update sealed paper ledger" (python tools/ghcopilot_paper_monitor.py), exit 1.
- Log (--log-failed): "Market data errors persisted; inspect public monitor" then
  {"candidates": ..., "observations": 1, "errors": [{"trade": "00221d5f6922f7600a50bd85", "error": "Market data unavailable; pass 1 query1.finance.yahoo.com: ValueError; pass 1 query2...; pass 2 query1...; pass 2 query2...: ValueError"}]}
- Classification: UPSTREAM (Yahoo Finance data source), not a repo code defect. All four fetch passes failed identically.
- Disposition: no code change proposed. If a third consecutive red appears, the symbol is likely delisted/bad rather than transient - re-open and inspect the trade id.
