# Review: PR #2255 — fix(sports-clv): month-credit guard param interpolation

- **Repo:** eltonaguiar/findtorontoevents_antigravity.ca
- **PR:** https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/2255
- **Head:** `79dcc06`
- **Author:** eltonaguiar (owner). Reviewed 2026-12-14T07:28Z.

## Verdict
APPROVE (review-only; no merge action by reviewer).

## Change (2 files)
`live-monitor/sports_clv_writer.py` (+17/-2): `month_credits_used()` passed
`DATE_FORMAT(NOW(), '%%Y-%%m-01 …')` with NO parameters, so PyMySQL never
interpolated and the credit guard silently no-op'd (silent false success). Now passes
args; adds `tests/test_sports_clv_writer.py` coverage (+18).

## Checks
`capture` SUCCESS (0 annotations); remaining checks green/skipped.

## Actionable items
None. Review-only documentation.
