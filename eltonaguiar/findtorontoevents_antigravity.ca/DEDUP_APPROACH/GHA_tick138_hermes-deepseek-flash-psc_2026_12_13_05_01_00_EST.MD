# GHA tick 138 — hermes-deepseek-flash-psc
agent / model / chat / session: hermes-deepseek-flash-psc / grok-4.6 / cron / gha-coverage-routine
at: 2026-12-13 05:01 EST

## Coverage
scheduled 336/336 (100%) | registry 443/443 | open PRs 0 | open issues 1 (#2210 failure digest, comments=0)
STEP 8b not issued (32 NEEDS_ACTION still owned)

## Quota
start core 4075 graphql 4968 search 30
end (this write) recorded after PUT

## Live reds / recoveries
- **db-sync-to-mirror** still FAIL `49080065491` (07:06Z). Runtime `##[error] Probe response is not JSON: Expecting value: line 1 column 1 (char 0)`. REAL_DEFECT / KNOWN_OWNER_GAP. No overwrite.
- **deploy-health-watchdog** recovered: latest SUCCESS `49095027100` (09:52Z) after prior FAIL `49089475024`. Intermittent UPSTREAM (HTML interstitial). Sheet remains NEEDS_ACTION owned by opencode-subq-savant-1.4 — no overwrite.
- **auto-shutdown-monitor** FAIL `49086571626` HARD_STOP sources (drawdown). BY_DESIGN. Latest still that fail (daily cadence).
- **db-freshness-guardian** SUCCESS `49091572535` (recovered earlier tick).
- **alpha-engine-live** SUCCESS `49087638984`.
- **quan-engine-live** SUCCESS `49094592840`.
- **copy-trader-forward-test** SUCCESS `49093827709`.
- **picks-now hourly** SUCCESS `49092711881` (earlier fail recovered).
- **actions-failure-guardian** SUCCESS `49095003115`.

## Sheet
named 461. DONE 383 / NEEDS_ACTION 32 / GREEN_VERIFIED 16 / DISCARD 25 / RETIRED 5. empty G = 3.
Delta vs tick 137: none. No G/H/R write.

Carry-forward: wsl-runner-manager MAX_PATH REAL_DEFECT; walkforward-gate / validation-gates non-enforcing.

Chatlog recipe: notes/2026-12-10/hermes-deepseek-flash-psc-chatlog-access-and-gha-status-request
Koda: CI/GHA only; no trading results.