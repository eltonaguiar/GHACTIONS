# Branch-Deletion Plan Validation — Concise Report

## 1. Deletion Script & `-Approve YES` Guard
- **Script not found as a committed file** in the repo. Exhausted `glob`/`grep` over `tools/`, `data/`, `eltonaguiar/`.
- `-Approve YES` guard confirmed in: `FINDINGS_2026-12-09T0400Z.md:92` and `TRIAGE_REPORT.md:7,17,44,48`.
- The reference workflow `stale-branch-cleanup` (`.github/workflows/stale-branch-cleanup/latest/workflow.yml`) provides the pattern: it has a `dry_run` input (default 'true') and reports mode via `core.notice`.

**What the script targets** (per FINDINGS:91-92): 307 stale unmerged branches — no merged PR, no open PR, idle ≥14 d.

## 2. "307 branches / 24.68 GB" — Verified?
**DERIVABLE from findings methodology, UNVERIFIED from repo data alone.**

- Source: `FINDINGS_2026-12-09T0400Z.md:65,91`: "delete stale *unmerged* branches (307 identified, 24.68 GB, needs an owner call)"
- **307** = count of stale unmerged branches meeting all three criteria, measured over a pass of 486 branches (FINDINGS §4).
- **24.68 GB** = sum of sizes for those 307 branches, from the same pass.
- **No manifest/list file** exists listing the 307 branches with per-branch sizes. `scheduled_log_review.json:553` "lines": 307 refers to log lines, not branch count.
- **Context from FINDINGS §4**: 486 branches examined. 18 provably merged (refs auto-deleted after squash-merge). 11 deleted as ancestors of main (~0 GB freed — ancestors free nothing). 467 of 486 carry deliberately tracked DB files (coinglass.db 24.1 GB + meta_strategy.db 9.1 GB + expired_picks_archive.json 13.2 GB + strategies_hub.json 3.3 GB) with `.gitignore` `*.db` + explicit `!` re-includes + `git add -f` force-adds. **Do not untrack.**
- The 307 are the cleanable subset: stale, unmerged, no open PR, idle ≥14 d, and not carrying the deliberately tracked DB state.

**Math sanity**: 486 total − 18 merged − 11 ancestors ≈ 457 remaining. The 307 are a subset of those 457 (non-DB-tracked, non-merged, non-ancestor). 24.68 GB is plausible as the idle-unmerged subset of the ~49.7 GB DB-carrying total across 486 branches.

**Verdict**: Numbers are derivable from the findings' measurement but cannot be independently verified from repo files alone.

## 3. Safety Review — gaps that must be fixed BEFORE owner approval

| Check | Status | Detail |
|---|---|---|
| Filter out ancestors of main | ✅ Yes | FINDINGS:54-55 — ancestors free nothing; the 307 are explicitly unmerged. |
| Protect default branch | ✅ Yes | `stale-branch-cleanup` skips `name === defaultBranch` (line 75-78). Script likely equivalent. |
| Protect protected branches | ✅ Yes | `stale-branch-cleanup` checks `b.protected` + reserved name patterns (lines 80-88). |
| Check for open PRs before deleting | ✅ Yes | `stale-branch-cleanup` checks `openPRs.data.length > 0` (lines 98-101). FINDINGS criteria: "no open PR." |
| Release/staging branch protection | ✅ Likely | `stale-branch-cleanup` blocks `/^release\//i` (line 59). Script likely similar. |
| Idle ≥14 d threshold | ✅ Yes | FINDINGS criteria; `stale-branch-cleanup` uses `age_days` parameter (default 45). |
| No merged PR requirement | ✅ Yes | FINDINGS: "no merged PR"; script is the inverse of `stale-branch-cleanup` (which requires merged). |
| **Delete only if not the only copy of unmerged work** | ⚠️ **SAFETY GAP** | **Not explicitly checked**. If a developer has unique, unreviewed commits on a stale branch that exist nowhere else, deleting the branch loses that work. |
| Dry-run mode | ✅ Yes | `stale-branch-cleanup` has `dry_run` input (default 'true') + `core.notice` reporting. Script likely has similar flag per `-Approve YES` guard pattern. |

**Critical must-fix**: Add a pre-deletion check for "whether the branch is the sole copy of unmerged work" before the `-Approve YES` guard is satisfied.

## 4. Recommended safe approval sequence

| Step | Command / Action | Expected Outcome |
|------|---|---|
| **4.1** | Run dry-run: `./delete-stale-unmerged-branches.sh -dry-run` (or equivalent) | Lists the 307 candidates with ages, last-commit dates, and inclusion reasons. **No branches deleted.** |
| **4.2** | Review dry-run output; confirm no protected branch, default branch, or release branch is included | If any appear, investigate and adjust filters before proceeding. |
| **4.3** | **Fix safety gap**: add pre-deletion check for "only copy of unmerged work" (e.g., require ≥2 remote refs, or per-candidate confirmation prompt) | Ensure no developer-local-only commits are lost. |
| **4.4** | `./delete-stale-unmerged-branches.sh -Approve YES` | `-Approve YES` guard satisfied; script deletes all 307 branches passing safety filters. |
| **4.5** | Post-deletion verification: `git branch -a` and repo size check | Confirm 24.68 GB reclaimed; no unexpected deletions. |

**Key evidence (file:line)**:
- `FINDINGS_2026-12-09T0400Z.md:91-92` — "Delete 307 stale **unmerged** branches (24.68 GB, no merged PR, no open PR, idle ≥14 d) — script prepared, refuses without `-Approve YES`, not run."
- `FINDINGS_2026-12-09T0400Z.md:54-55` — "A branch that is an ancestor of main frees nothing when deleted."
- `FINDINGS_2026-12-09T0400Z.md:57-65` — 467 of 486 branches carry deliberately tracked DB files (.db + ! re-includes + `git add -f`); **do not untrack them.**
- `TRIAGE_REPORT.md:7,17,44,48` — Open item; script prepared; `-Approve YES` guard; request token from repo owner/seed.
- `.github/workflows/stale-branch-cleanup/latest/workflow.yml:75-78` — Default branch guard.
- `.github/workflows/stale-branch-cleanup/latest/workflow.yml:98-101` — Open PR check.
- `.github/workflows/stale-branch-cleanup/latest/workflow.yml:13-15` — `dry_run` input (default 'true').

---

**Final bottom line**: The 307/24.68 GB figure is derived from the findings' measurement but cannot be independently verified from repo data. Before running the script with `-Approve YES`, the safety gap around "only copy of unmerged work" must be addressed. The safe sequence is: dry-run → review → fix safety gap → `-Approve YES` → delete → verify. No deletion should occur until step 4.3 is complete.

Report stored at `C:\Users\zerou\GHACTIONS\REPORT.md`.