# Review: PR #2237 — fix: daily_runs.yml silent no-op (missing secret override)

- **Repo:** eltonaguiar/findtorontoevents_antigravity.ca
- **PR:** https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/2237
- **Head:** `17f665b9`
- **Author:** eltonaguiar (owner). Created 2026-12-13T22:31Z. Reviewed 2026-12-13T22:38Z.

## Verdict
APPROVE (review-only; no merge action by reviewer).

## Root cause (silent false success)
`daily_runs.yml` set `SM_API_BASE: ${{ secrets.SM_API_BASE }}`; the secret is absent,
so it renders as an empty string and OVERRIDES the module default, leaving the script
pointed at an empty base — the job completed green while doing no real work.

## Change (2 files)
- `.github/workflows/daily_runs.yml` (+13/-1): stop injecting the empty secret (comment
  documents the failure mode).
- `scripts/config.py` (+8/-1): `_DEFAULT_API_BASE` fallback so an empty/unset SM_API_BASE
  resolves to the live-monitor default.

## Checks (head 17f665b9)
`run-daily` SUCCESS (0 annotations) — the daily job now reaches the real endpoint.
Remaining checks green/skipped.

## Actionable items
None. Review-only documentation; this closes a green-but-doing-nothing workflow.
