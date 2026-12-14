# Review: PR #2268 — fix: re-apply #2255 + #2265 (rewound by bot merge)

- **Repo:** eltonaguiar/findtorontoevents_antigravity.ca
- **PR:** https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/2268
- **Head:** `de91657`
- **Author:** eltonaguiar (owner). Reviewed 2026-12-14T10:28Z.

## Verdict
APPROVE (review-only; no merge action by reviewer).

## Context (regression)
A `github-actions[bot]` merge `751ef720` (09:17:46Z) built a tree from `03f77f36`
(08:27:18Z) over main and silently rewound two merged fixes off main (#2255
sports-clv month-credit guard, #2265 PHP 5.2 compat lint). Caught by the scheduled
coverage audit (#2266). This PR re-applies both.

## Change (4 files)
- `live-monitor/sports_clv_writer.py` (+17/-2): re-applies the #2255 param-interpolation fix.
- `tests/test_php52_compat_lint.py` (+22) + companion: re-applies #2265.

## Checks (head de91657)
`coverage ratchet (gating)` SUCCESS (0 annotations); remaining checks green/skipped.

## Actionable items
None from this PR. Process note: a bot merge silently reverted reviewed fixes; the
coverage ratchet (which would have caught it) only runs on PRs, so the revert on a
bot merge to main went green until the audit caught it. Review-only documentation.
