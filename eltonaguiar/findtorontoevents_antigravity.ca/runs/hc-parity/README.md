# hc-parity.yml

Workflow file: `.github/workflows/hc-parity.yml`

## Runs (latest 2)

| run_id | event | status | conclusion | created_at |
|---|---|---|---|---|---|
| 47939450497 | pull_request | completed | success | 2026-12-07T22:57:16Z |
| 47938036796 | pull_request | completed | success | 2026-12-07T22:49:00Z |

## Review verdict: RED

- root cause: 1/3500 divergent: commodity_rsi_divergence::BZ=F -> JS hc_tier null vs Python grade-a
- action: Align JS gate with Python (or vice versa) for BZ=F; add to parity baseline

_reviewed snapshot 2026-12-08_