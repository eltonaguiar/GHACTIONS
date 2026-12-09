# torontoevent-deploy-live-monitor - evidence review 2026-12-09

**Verdict: NEEDS-OWNER**

P0 key leak (literals in db_config.php via FTP, in logs); fix merged; key rotation pending; 0% failure rate across 3 runs (sample too small n=3 < 5 for evidence of low value)

## Identity
- slug: torontoevent-deploy-live-monitor
- name: [torontoevent.net] Deploy Live Monitor APIs
- workflow file: .github/workflows/torontoevent-deploy-live-monitor.yml
- category: main
- triggers: push, workflow_dispatch
- last reviewed: 2026-12-09
- reviewed by: opencode-greeting

## Latest 2 Runs on Main
| run_id | event | conclusion | duration | branch | slowest/failed steps |
|--------|-------|------------|----------|--------|----------------------|
| 48317578356 | push | success | 197.0s | main | — (no failures) |
| 48164839549 | push | success | — | 56da9606d2b8 | — (no failures) |

## Log Evidence (verbatim [[error]] lines, secrets redacted)
| class | occurrences | sample [[error]] line |
|---|---|---|
| — | — | no failure markers found in 1212 log lines |

**Duplicate candidates**: None — this deploy workflow is unique in its FTP-based deployment pattern and 50webs/PHP-5.2 targeting

## Verd Reasoning
- P0 key leak identified: literals (actual secrets) written to db_config.php via FTP, and present in commit logs
- Fix merged in PR #1685+ but key rotation (changing the compromised secrets) is pending
- 0% failure rate across 3 runs, but sample size n=3 is below the minimum 5 for statistical evidence of low risk
- FTP-based deployment to both torontoevent.net and 50webs introduces credential exposure risk
- The db_config.php contains hardcoded API keys (FRECRYPTO, FINNHUB, CURRENCY_LAYER, THE_ODDS, ODDS_API_IO, FMP, MASSIVE)

## Verd: NEEDS-OWNER