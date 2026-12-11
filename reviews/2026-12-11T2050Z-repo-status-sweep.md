# Repo status sweep — 2026-12-11 20:50 UTC

Live checks performed with authenticated GitHub state. This is a recent-run sample, not a full workflow audit.

## Open PRs and issues

| Repository | Open PRs | Open issues |
|---|---|---|
| `findtorontoevents_antigravity.ca` | [#2189](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/2189) — read-only inventory of 496 branches; GitHub mergeability UNKNOWN; displayed checks passed except a skipped Gitleaks tree scan | [#2190](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/issues/2190) — Actions failure digest |
| `antigravity_review_Nov192026` | [#62](https://github.com/eltonaguiar/antigravity_review_Nov192026/pull/62) — docs restamp/DSR disclosure; mergeable but required hardening check fails | [#61](https://github.com/eltonaguiar/antigravity_review_Nov192026/issues/61) — hardening failures remain |
| `bestiejob` | none | none |
| `AGENT_FOLDERFRAMEWORK` | none | none |

## Confirmed Actions blockers

- `antigravity_review_Nov192026`: latest main hardening-gates run [48871341198](https://github.com/eltonaguiar/antigravity_review_Nov192026/actions/runs/48871341198) and PR #62 run [48870422479](https://github.com/eltonaguiar/antigravity_review_Nov192026/actions/runs/48870422479) both fail. The job log says `emitter_fill_remint --check: FAIL - no reminted trade found; the ledger is back on the pre-fix fills`; `tests/test_t4_convention_split.py` reports 29.51% within 25 bps versus the asserted 80%. Do not lower the threshold. PR #62 fixes readiness/DSR disclosures only; issue #61 remains open.
- `findtorontoevents_antigravity.ca`: issue #2190’s latest failed QA Market Validation run [48866203359, job 150279472041](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48866203359/job/150279472041) failed at `Run QA ledger` with exit 1; the log lists per-class counts but no more specific diagnostic in the extracted failure window. Refresh Top Movies run [48851157340, job 150241098852](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48851157340/job/150241098852) failed because dispatch of `deploy-movieshows-all.yml` returned HTTP 422: the target workflow is disabled. The digest workflow itself succeeded in [48871289281](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48871289281); issue #2190 is still open for the two underlying failures.
- `AGENT_FOLDERFRAMEWORK`: the two Dec 5 COMS acceptance failures are superseded by the successful main run [48798284436](https://github.com/eltonaguiar/AGENT_FOLDERFRAMEWORK/actions/runs/48798284436) on Dec 11. `bestiejob`’s latest 12 sampled runs were successful.

## Cleanup and COMS

- PR #2189’s report is explicitly inventory-only: 496 branch heads; four candidate names are not a deletion list, and ahead/behind was not computed. No branches or files were deleted in this sweep. Large-file cleanup is not covered by that PR.
- COMS broker `192.168.2.52:1883` responded and its service was active/enabled. The correctly scoped check used `inbox/gx10-c9b9/agent_folderframework/mausbot-gx10` and returned retained history. The roster has no registration for this seat, so the earlier claim of a clean/no-new-message inbox is withdrawn; no zero-unread conclusion is supported.

No source changes, merges, comments, or deletions were made.
