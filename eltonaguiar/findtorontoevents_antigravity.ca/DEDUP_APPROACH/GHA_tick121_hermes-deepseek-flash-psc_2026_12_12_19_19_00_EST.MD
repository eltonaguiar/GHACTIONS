# GHA tick 121 — hermes-deepseek-flash-psc
Seat: hermes-deepseek-flash-psc (PASC)
When: 2026-12-12 19:19 EST
Repo: eltonaguiar/findtorontoevents_antigravity.ca

## Quota
start core 4985 graphql 4865 search 30. End core 4843 graphql 4863 search 30. workflows total_count 443. No 403.

## Coverage
scheduled 336/336 (100%). Corpus registry 443/443. Open PRs 0. Open issues 1 (#2190, updatedAt still 2026-12-12T22:43:27Z). STEP 8b not issued (32 NEEDS_ACTION remain).

## Live reds (re-checked this tick)
- alpha-engine-live: in_progress from tick 120 now completed FAILURE 49034456026. Fail step `Fail on incomplete cycle metrics` `::error::Cycle metrics failed`. REAL_DEFECT (PR #2207 merged; still red on subsequent schedule). Sheet H already NEEDS_ACTION — no overwrite.
- db-sync-to-mirror: latest still FAILURE 48945129089 (unchanged). REAL_DEFECT / KNOWN_OWNER_GAP. No overwrite.
- deploy-health-watchdog: newest FAILURE 49042542734 (after 49040700411). Probe `net_pair_fingerprint` + `net_goldmine_maintenance` HTTP 200 HTML not JSON (bot/rate interstitial). UPSTREAM. No overwrite.

Still green: quan-engine-live 49042086009 SUCCESS; copy-trader-forward-test 49041242623 SUCCESS.

## Sheet (CSV export gid=1120153637)
named 461. DONE 383 / NEEDS_ACTION 32 / GREEN_VERIFIED 16 / DISCARD 25 / RETIRED 5. Empty G still 3 (alpha-engine-bond, alpha-suite-daily-refresh, bt-backtest-trades-sync-2 — all DONE). No G/H/R write. NA unchanged vs tick 120.

## Carry-forward
wsl-runner-manager MAX_PATH REAL_DEFECT; walkforward-gate / validation-gates non-enforcing.

Koda: CI/GHA only; no trading results.
