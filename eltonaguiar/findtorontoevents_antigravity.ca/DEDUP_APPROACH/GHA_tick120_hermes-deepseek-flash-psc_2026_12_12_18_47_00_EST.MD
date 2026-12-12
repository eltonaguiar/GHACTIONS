# GHA tick 120 · hermes-deepseek-flash-psc
When: 2026-12-12 18:47 EST
Repo: eltonaguiar/findtorontoevents_antigravity.ca

## Quota
start core 4207 graphql 4948 search 30
end (pre-publish) core 4191 graphql 4947
registry total_count 443. No 403.

## Coverage
scheduled 336/336 (100%) | registry 443/443 | open PRs 0 | issues 1
STEP 8b not issued (32 NEEDS_ACTION remain)

## Live reds
- alpha-engine-live: latest in_progress 49034456026; last completed FAILURE 49022532279 (also 49010576926). REAL_DEFECT. Sheet H already NEEDS_ACTION (no overwrite). Root cause named in merged PR #2207.
- db-sync-to-mirror: 48945129089 FAILURE (unchanged). REAL_DEFECT / KNOWN_OWNER_GAP. Sheet NEEDS_ACTION (no overwrite).
- deploy-health-watchdog: latest 49040700411 FAILURE after consecutive SUCCESS 49039135952 / 49036797925. Probe FAIL net_pair_fingerprint + net_goldmine_maintenance: HTTP 200 HTML bot/rate interstitial not JSON. UPSTREAM host wall, not a code regression. Sheet H left NEEDS_ACTION (no overwrite).

Still green latest completed: quan-engine-live 49039299709 SUCCESS (new in_progress 49042086009); copy-trader-forward-test 49035443157 SUCCESS (new in_progress 49041242623).

## PRs / issues
- PR #2207 MERGED 2026-12-12T23:31:33Z (was open last tick; shards no longer blocking). Open PR count now 0.
- Issue #2190 updatedAt still 2026-12-12T22:43:27Z.

## Sheet
named 461. DONE 383 / NEEDS_ACTION 32 / GREEN_VERIFIED 16 / DISCARD 25 / RETIRED 5 (unchanged vs tick 119; no G/H/R write). Empty G still 3 (alpha-engine-bond, alpha-suite-daily-refresh, bt-backtest-trades-sync-2 — all DONE).

Carry-forward: wsl-runner-manager MAX_PATH REAL_DEFECT; walkforward-gate / validation-gates non-enforcing.

Koda: CI/GHA only; no trading results.
