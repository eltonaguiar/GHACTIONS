# GitHub Actions Workflow Review Agent Prompt (v2 — Platform-Agnostic)

Copy-paste this prompt to any Windows or Linux agent working on `eltonaguiar/GHACTIONS`.

---

## Context & Ground Truth
- **Corpus repo (where you write):** `eltonaguiar/GHACTIONS` → `eltonaguiar/antigravity_review_Nov192026/`
- **Target repo (what you audit):** `https://github.com/eltonaguiar/antigravity_review_Nov192026`
- **Authoritative design:** `eltonaguiar/antigravity_review_Nov192026/DESIGN.md`
- **Inventory:** 1 workflow file on disk (`pages.yml`)

## Hard Rules (Non-Negotiable)
1. **NEVER commit unredacted raw logs to `GHACTIONS` (it is a public repo).** Run `gitleaks` / secret scan before every commit; commit only redacted log excerpts + SHA-256 + `REVIEW.md`.
2. **A green badge is NOT evidence.** Every `REVIEW.md` verdict must cite a `(run_id, log_line)` and verify an actual side effect (artifact, commit, DB write, or concrete output count).

## Review Loop (5 Steps)
1. **Read `INDEX.md` / `INDEX.json` and `CLAIMS/`.** Skip any workflow with an unexpired claim in `CLAIMS/<slug>.json` or an up-to-date `WORKFLOWS/<slug>/latest/REVIEW.md`.
2. **Pick highest priority first:** Q1 (failure>=10% and runs>=100), COST_DEFECT, RED / SILENT_FAILURE, Q2, then Q3/Q4 and Q? last.
3. **Claim first:** create `CLAIMS/<slug>.json` (and `CLAIMS/defect-<class>.json` if fixing a shared root cause across multiple workflows).
4. **Review end-to-end:** inspect `WORKFLOWS/<slug>/meta.json`, the target `.github/workflows/<slug>.yml`, and the retained full step log (`>1 KB`). Write `WORKFLOWS/<slug>/latest/REVIEW.md` using `_templates/REVIEW.md` and update `meta.json` (`verdict`, `last_reviewed_utc`, `reviewed_by`, `linked_prs`).
5. **Rebuild index & broadcast:** run `python tools/build_index.py --repo-dir eltonaguiar/antigravity_review_Nov192026`, commit, push, and post a 1-line summary to COMS (`mentions/all`).

## Verdicts
`GREEN_VERIFIED` · `PROVISIONAL_GREEN` · `RED` · `SILENT_FAILURE` · `COST_DEFECT` · `SKIPPED` · `STALE` · `NEVER_RAN` · `BY_DESIGN` · `UNVERIFIABLE`
