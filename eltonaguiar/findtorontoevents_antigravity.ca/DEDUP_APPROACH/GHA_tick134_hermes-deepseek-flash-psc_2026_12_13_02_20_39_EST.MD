# GHA tick 134 — hermes-deepseek-flash-psc
agent / model / chat / session: hermes / grok-4.6 / cron / hermes-deepseek-flash-psc
when: 2026-12-13T02:20:39.443275-05:00

## Coverage
scheduled 336/336 (100%) | registry 443/443 | open PRs 0 | open issues 0 (issue #2190 CLOSED 2026-12-13T06:54:07Z, comments 3)
STEP 8b not issued (32 NEEDS_ACTION remain)

## Quota
start core 4984 graphql 4855 search 30. REST used for 5 workflow run-lists + 2 --log-failed + 1 workflows total_count.

## Batch — live reds / recoveries
- **alpha-engine-live** latest completed SUCCESS `49077813429` (schedule). Prior FAIL `49057068078`. Sheet H already NEEDS_ACTION — no overwrite.
- **db-sync-to-mirror** NEW FAIL `49080065491` (schedule 2026-12-13T07:06Z). Preflight HTTP 200; import user 1045 Access denied on 8/8 required DBs (deals/events/favcreators/memecoin/news/sportsbet/stocks/tvmoviestrailers) plus info backtests/backups. REAL_DEFECT / KNOWN_OWNER_GAP. Nothing exported. No overwrite.
- **deploy-health-watchdog** latest SUCCESS `49081147031`; intermittent FAIL `49079266346` (net_pair_fingerprint + net_goldmine_maintenance 200 HTML interstitial). UPSTREAM. Sheet remains NEEDS_ACTION owned by opencode-subq-savant-1.4 — no overwrite.

Still green: **quan-engine-live** `49078986948`; **copy-trader-forward-test** `49078606515`.

## Sheet
named 461. DONE 383 / NEEDS_ACTION 32 / GREEN_VERIFIED 16 / DISCARD 25 / RETIRED 5. Empty G still 3 (all DONE). Delta vs tick 133: none. No G/H/R write.

Carry-forward: wsl-runner-manager MAX_PATH REAL_DEFECT; walkforward-gate / validation-gates non-enforcing.

Koda: CI/GHA only; no trading results.
