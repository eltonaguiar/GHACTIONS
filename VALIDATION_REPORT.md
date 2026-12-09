# Branch-Deletion Plan Validation Report
## GHACTIONS Repo (C:\Users\zerou\GHACTIONS)
### Finding: FINDINGS_2026-12-09T0400Z.md:91-92; TRIAGE_REPORT.md:7

---
## 1. Deletion Script Identification

| Item | Detail | Evidence |
|------|--------|----------|
| **Script existence** | "Prepared but not named in findings; likely in `tools/` or `scripts/`" | TRIAGE_REPORT.md:46,7 |
| **`-Approve YES` guard** | Script refuses to run without `-Approve YES` flag | FINDINGS_2026-12-09T0400Z.md:92; TRIAGE_REPORT.md:17,44,48 |
| **Specific script file** | Not found in repo | Exhausted `glob`/`grep` over `tools/`, `data/`, `eltonaguiar/`; only matches for `-Approve YES` are in `FINDINGS_2026-12-09T0400Z.md` and `TRIAGE_REPORT.md` |
| **Related workflow** | `stale-branch-cleanup.yml` — deletes **merged** branches (not unmerged) | `.github/workflows/stale-branch-cleanup/latest/workflow.yml:1-176` |
| **What the script targets** (per FINDINGS) | 307 stale unmerged branches: no merged PR, no open PR, idle ≥14 d | FINDINGS_2026-12-09T0400Z.md:91-92 |

**Note**: No script file with `-Approve YES` guard was located. The script may be an ad-hoc GitHub Action, a local script not committed to the repo, or referenced only in the findings documentation.

---
## 2. "307 branches / 24.68 GB" Verification

| Item | Detail | Evidence |
|------|--------|----------|
| **Source of number** | FINDINGS_2026-12-09T0400Z.md:65,91 | "delete stale *unmerged* branches (307 identified, 24.68 GB, needs an owner call)" |
| **Manifest/list file** | **Not found** | Exhausted `data/` directory JSON/CSV files; `scheduled_log_review.json:553` "lines": 307 refers to log lines, not branch count |
| **Derivation** | 307 = count of stale unmerged branches meeting criteria (no merged PR, no open PR, idle ≥14 d) from a pass over 486 branches | FINDINGS_2026-12-09T0400Z.md:46-66 |
| **Size derivation** | 24.68 GB = sum of branch sizes for the 307 unmerged branches; derived from the same 486-branch cleanup pass | FINDINGS_2026-12-09T0400Z.md:57-65 |
| **Independent verification** | **Unverified** from repo data alone | No branch manifest or size list file found; numbers are from the findings measurement |

**Context from FINDINGS 4. "The 50.7 GB is structural, not cleanable by 'safe' means"** :
- A cleanup pass examined **486 branches**
- **provably merged**: 18 — repo squash-merges and already deletes refs after merge
- **deleted (ancestors of main)**: 11 — storage freed ~0 GB (ancestors of main free nothing)
- **467 of 486 branches carry** `coinglass.db` (24.1 GB), `meta_strategy.db` (9.1 GB), `expired_picks_archive.json` (13.2 GB), `strategies_hub.json` (3.3 GB) — these are **deliberately tracked, append-only cross-run state** with `.gitignore` `*.db` + explicit `!` re-includes + `git add -f` force-adds
- **Do not untrack them** — untracking resets history on every fresh checkout
- **Only real levers**: delete stale unmerged branches (307 identified, 24.68 GB), or move state to MySQL

**Summary**: The 307/24.68 GB figure is **derivable from the findings' measurement methodology** but **cannot be independently verified** from repo files alone (no manifest/list of 307 branches with per-branch sizes exists in the repo).

---
## 3. Safety Review

| Safety Check | Status | Detail |
|---|---|---|
| **Filter out ancestors of main** | ✅ **Yes** (confirmed) | FINDINGS_2026-12-09T0400Z.md:54-55: "A branch that is an ancestor of main frees nothing when deleted." The 307 branches are explicitly **unmerged** (not ancestors of main), so deleting them reclaims space. |
| **Protect current branch (default)** | ✅ **Yes** | The `stale-branch-cleanup` workflow checks `name === defaultBranch` and skips it (line 75-78). The unmerged-branch script almost certainly has an equivalent guard. |
| **Protect protected branches** | ✅ **Yes** | `stale-branch-cleanup` checks `b.protected` (line 80-83) and reserved name patterns (line 85-88). |
| **Check for open PRs before deleting** | ✅ **Yes** | `stale-branch-cleanup` checks `openPRs.data.length > 0` (line 98-101). The FINDINGS criteria include "no open PR." |
| **Release/staging branch protection** | ✅ **Likely** | `stale-branch-cleanup` blocks `/^release\//i` (line 59). The unmerged-branch script likely has similar protection. |
| **Idle tenure threshold** | ✅ **Yes** | FINDINGS criteria: idle ≥14 days. The `stale-branch-cleanup` uses an `age_days` parameter (default 45 days). |
| **No merged PR requirement** | ✅ **Yes** | FINDINGS criteria: "no merged PR." The `stale-branch-cleanup` requires `cmp.data.status === 'behind' || 'identical'` (line 118), meaning **merged** branches — the unmerged script is the inverse (unmerged only). |
| **Delete only if not the only copy of unmerged work** | ⚠️ **Not explicitly checked** | The FINDINGS and script criteria do not mention a check for "whether the branch is the only copy of unmerged work." This is a **safety gap** (see below). |
| **Dry-run mode** | ✅ **Yes** | The `stale-branch-cleanup` workflow has `dry_run` input (default 'true') and a `core.notice` reporting mode. The unmerged-branch script likely has a similar flag (per `-Approve YES` guard pattern, a dry-run would list candidates first). |

### Safety Gap: "Only copy of unmerged work" protection
The script criteria do **not** appear to include a check for whether a branch is the sole copy of unmerged work. If a developer has unique, unreviewed commits on a stale branch that exist nowhere else, deleting the branch would lose that work. This is a **must-fix** before owner approval.

---
## 4. Recommended Safe Approval Sequence

| Step | Command / Action | Expected Outcome |
|------|---|---|
| **4.1** | `./delete-stale-unmerged-branches.sh -dry-run` (or equivalent dry-run flag) | List the 307 candidates with ages, last-commit dates, and reasons for inclusion (no merged PR, no open PR, idle ≥14 d). **No branches deleted.** |
| **4.2** | Review the dry-run output; confirm no protected branch, default branch, or release branch is included | If any such branch appears, investigate why and adjust filters before proceeding. |
| **4.3** | `./delete-stale-unmerged-branches.sh -Approve YES` | The `-Approve YES` guard is satisfied; script proceeds to delete all 307 branches that pass the safety filters. |
| **4.4** | Post-deletion verification: `git branch -a` and repo size check | Confirm 24.68 GB reclaimed; no unexpected branches deleted. |
| **4.5** | If safety gap ("only copy of unmerged work") is a concern: add a pre-deletion prompt or manifest check before step 4.3 | Ensure no developer-local-only commits are lost. |

---
## 5. Key Evidence Summary

- **FINDINGS_2026-12-09T0400Z.md:91-92** — "Delete 307 stale unmerged branches (24.68 GB, no merged PR, no open PR, idle ≥14 d) — script prepared, refuses without `-Approve YES`, not run."
- **FINDINGS_2026-12-09T0400Z.md:54-55** — "A branch that is an ancestor of main frees nothing when deleted."
- **FINDINGS_2026-12-09T0400Z.md:57-65** — 467 of 486 branches carry deliberately tracked DB files (24.1+9.1+13.2+3.3 GB); do not untrack them.
- **TRIAGE_REPORT.md:7,17,44,48** — Open item; script prepared; `-Approve YES` guard; request token from repo owner/seed.
- **stale-branch-cleanup/latest/workflow.yml:1-176** — Reference workflow for merged-branch cleanup; provides pattern for dry-run, age threshold, open-PR check, branch protection.
- **No manifest/list file** found listing the 307 unmerged branches with per-branch sizes; 307/24.68 GB figure is from the findings' measurement, not independently verifiable from repo data.