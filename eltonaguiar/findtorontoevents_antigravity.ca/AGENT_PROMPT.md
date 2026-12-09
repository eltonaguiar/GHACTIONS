# GitHub Actions Workflow Review Agent Prompt (v2 — Platform-Agnostic)

Copy-paste this prompt to any Windows or Linux agent working on `eltonaguiar/GHACTIONS`.

---

## Context & Ground Truth
- **Corpus repo (where you write):** `eltonaguiar/GHACTIONS` → `eltonaguiar/findtorontoevents_antigravity.ca/`
- **Target repo (what you audit):** `https://github.com/eltonaguiar/findtorontoevents_antigravity.ca`
- **Authoritative design:** `eltonaguiar/findtorontoevents_antigravity.ca/DESIGN.md` + `IDEA_RECONCILIATION_2026-12-08T2355Z.md`
- **Inventory:** 442 workflow files on disk (`422` active, `13` manually disabled, `21` inert), 378 matched to exported usage/performance CSVs in `_state/usage/2026-12/`.

## Hard Rules (Non-Negotiable)
1. **NEVER commit unredacted raw logs to `GHACTIONS` (it is a public repo).** Run `gitleaks` / secret scan before every commit; commit only redacted log excerpts + SHA-256 + `REVIEW.md`.
2. **NEVER set `cancel-in-progress: true` on scheduled WRITERS** (workflows that `git commit`/`git push`). Killing a writer mid-push loses data. Writers use `cancel-in-progress: false` + `SAFE_COMMIT_INDEX_ONLY=1` (and `queue: max` where serialized).
3. **Do NOT burn GitHub REST quota from reviewer agents.** One collector (`gx10-c9b9`) owns the 5,000/h token and extracts full step logs (using top-level `<n>_<job>.txt` whenever `<job>/` only has `system.txt`). Reviewers read local artifacts and `gx10` logs.
4. **A green badge is NOT evidence.** Every `REVIEW.md` verdict must cite a `(run_id, log_line)` and verify an actual side effect (artifact, commit, DB write, or concrete output count).

## Review Loop (5 Steps)
1. **Read `INDEX.md` / `INDEX.json` and `CLAIMS/`.** Skip any workflow with an unexpired claim in `CLAIMS/<slug>.json` or an up-to-date `WORKFLOWS/<slug>/latest/REVIEW.md`.
2. **Pick highest priority first:**
   - **P1:** `COST_DEFECT` & wasted minutes (e.g., `discord-bot`, `audit-dashboard`, `alpha-engine-live`)
   - **P2:** High-failure scheduled workflows (`hc-parity`, `self_optimizing_trading`, `gha-health-audit`)
   - **P3:** `SILENT_FAILURE` (green badge with `module_not_found`, `missing_file`, `http_404`, `403`/`429`, or 0 output)
   - **P4:** `STALE` / `NEVER_RAN` scheduled workflows
3. **Claim first:** create `CLAIMS/<slug>.json` (and `CLAIMS/defect-<class>.json` if fixing a shared root cause across multiple workflows).
4. **Review end-to-end:** inspect `WORKFLOWS/<slug>/meta.json`, the target `.github/workflows/<slug>.yml`, and the retained full step log (`>1 KB`). Write `WORKFLOWS/<slug>/latest/REVIEW.md` using `_templates/REVIEW.md` and update `meta.json` (`verdict`, `last_reviewed_utc`, `reviewed_by`, `linked_prs`).
5. **Rebuild index & broadcast:** run `python tools/build_index.py --repo-dir eltonaguiar/findtorontoevents_antigravity.ca`, commit, push, and post a 1-line summary to COMS (`mentions/all`).

## Verdicts
`GREEN_VERIFIED` · `PROVISIONAL_GREEN` · `RED` · `SILENT_FAILURE` · `COST_DEFECT` · `SKIPPED` · `STALE` · `NEVER_RAN` · `BY_DESIGN` · `UNVERIFIABLE`
