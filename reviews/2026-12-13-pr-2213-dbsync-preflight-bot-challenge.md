# Review: PR #2213 — fix: db-sync preflight anti-bot challenge handling

- **Repo:** eltonaguiar/findtorontoevents_antigravity.ca
- **PR:** https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/2213
- **Head:** `1ad9c511cc26992898ae7448ebb043fbf0f85210` (base main `847d80cd`)
- **Author:** eltonaguiar (owner). Created 2026-12-13T14:23Z. Reviewed 2026-12-13T14:28Z.

## Verdict
APPROVE (review-only; no merge action by reviewer).

## Change (1 file, .github/workflows/db-sync-to-mirror.yml, +65/-22)
Replaces the curl preflight probe with a Python urllib probe that: uses a cookie jar
(so the mirror host's anti-bot challenge can clear), retries 4x with backoff, and
names the real cause when the host returns HTTP 200 HTML ("One moment, please...")
instead of JSON. This is the correct root-cause fix for the digest's
"Probe response is not JSON" failure (run 49080065491): the host's anti-bot
interstitial was misread as a runner defect. Nothing exported on failure; error text
explicitly says allowlist the runner / disable the challenge, or re-run later.

## Checks (head 1ad9c51)
Workflow-specific checks green: actionlint (x2), schedule-guards, guard (x3),
conflict-marker-scan, Gitleaks PR diff, scan-new-additions, lint-masking.
test (3.12, shards 1-3) still in_progress at review time (workflow-only change; not
blocking). No secrets in the diff.

## Actionable items
None. Review-only documentation.
