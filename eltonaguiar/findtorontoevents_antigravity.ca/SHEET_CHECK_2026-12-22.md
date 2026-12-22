# Google Sheet cross-check (2026-12-22 ~02:20Z)

Spreadsheet: 19W1UY08XNUKXhkmgCbaTXDFPohOq7jzrq2-wo9uFMoM ('Github actions tracker')

Tabs: GH ACtions (476 rows: 324 GREEN_VERIFIED, 58 BY_DESIGN, 22 SILENT_FAILURE, 20 RED, 13 NEVER_RAN, ...),
GHActionsBK_Dec92026_350pmEST, PRs, LatestRunSweep_20261221, CoverageGaps_20261221.

Cross-check: of the 475 GH ACtions rows, every row whose verdict is RED / NEEDS_ACTION / SILENT_FAILURE
matches the newest main run I have (445-run snapshot): 0 contradictions (no row labelled failing whose newest run succeeded).

Note: gwscli get_values returns 'values' at top level (get_spreadsheet wraps in 'content') -
an early read returned 0 rows because of that, not because the tabs were empty.
