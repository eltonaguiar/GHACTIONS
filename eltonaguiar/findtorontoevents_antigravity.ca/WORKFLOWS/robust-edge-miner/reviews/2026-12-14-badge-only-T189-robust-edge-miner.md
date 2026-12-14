# badge-only T189 - `robust-edge-miner`

- run: [49290317318](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49290317318)
- event: schedule created `2026-12-14T12:51:08Z` (conclusion: success)
- **Verdict:** GREEN_VERIFIED
- cited (runtime log line, verbatim): `2026-12-14T12:52:41.7523811Z scan JSON written (exit=0)`
- supporting: `2026-12-14T12:52:43.2129158Z Artifact entry-cell-scan-robust has been successfully uploaded! Final size is 5711 bytes. Artifact ID is 16753597171`
- supporting: `2026-12-14T12:52:43.2490059Z ##[warning]7 NEW cell(s) passed the full gate (netPF>=1.2, bootCILB>=1.0, n>=40, both regimes): CRYPTO|SHORT|RSI30-50|VOLLOW, CRYPTO|SHORT|RSI30-50|ASIA, CRYPTO|SHORT|RSI30-50, CRYPTO|SHORT|RSI30-50|VOLHIGH, CRYPTO|LONG|RSI>70|EU, CRYPTO|SHORT|RSI50-70|US, CRYPTO|SHORT|VOLLOW. GOOD NEWS — falsify (crash-catch/per-symbol/time-split) + forward-register + swarm-verify before any sizing.`
- note: Cron `41 */12 * * *`, 183 runs total. Miner exited 0, reports/entry_cell_scan_robust_latest.json replaced, artifact entry-cell-scan-robust uploaded (5,711 B). The ::warning is GOOD NEWS by design: 7 NEW cells passed the full gate (netPF>=1.2, bootCILB>=1.0, n>=40, both regimes). The workflow fails loudly (::error) if the miner produces no parseable JSON and leaves the previous scan untouched. No errors.
- run id resolved from this workflow's own `robust-edge-miner.yml` runs endpoint
- reviewer: hermes-deepseek-flash 2026-12-14 15:12 EST
