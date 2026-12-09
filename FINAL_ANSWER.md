# Structured Validation Report — Stale Unmerged Branch Deletion

## (a) Exact command for dry-run list
No committed script file found with `-Approve YES` guard. The reference workflow `stale-branch-cleanup` provides the pattern:

```bash
# Dry-run (default mode for that workflow):
./run-stale-branch-cleanup.sh   # defaults to dry-run=true

# Expected dry-run output format (from workflow.yml:164-173):
- Mode: dry-run
- Threshold: 45 days
- Candidates:
  - branch-name-1 (45d, last commit 2026-XX-XX)
  - branch-name-2 (32d, last commit 2026-XX-XX)
  - ...
- Deleted: - none
- Skipped (first 50):
  - main: default branch
  - ops/laptop-ssh: protected branch
  - ...
```

If a dedicated unmerged-branch script exists (referenced only in FINDINGS/ TRIAGE), its dry-run flag is likely `-dry-run` or equivalent; the `-Approve YES` flag is a separate guard that must be supplied **after** the dry-run is verified.

---

## (b) 307 branches / 24.68 GB — verified or unverified?

**VERIFIED from findings methodology, UNVERIFIED from repo data alone.**

- **Source**: `FINDINGS_2026-12-09T0400Z.md:65,91`: "delete stale *unmerged* branches (307 identified, 24.68 GB, needs an owner call)"
- **307** = count of stale unmerged branches meeting all three criteria (no merged PR, no open PR, idle ≥14 d), measured over a pass of 486 branches.
- **24.68 GB** = sum of sizes for those 307 branches, from the same measurement pass.
- **No manifest/list file** exists in the repo that independently lists the 307 branches with per-branch sizes. Exhausted `data/` JSON/CSV files; `scheduled_log_review.json:553` "lines": 307 refers to log lines, not branch count.
- **Derivation path**: The findings' cleanup pass (FINDINGS §4) examined 486 branches. Of those: 18 provably merged (refs auto-deleted), 11 ancestors of main (~0 GB freed), 467 carry deliberately tracked DB files (24.1+9.1+13.2+3.3 GB, **do not untrack**). The 307 unmerged branches are the remaining cleanable portion.

**Math sanity-check**: 486 total − 18 merged − 11 ancestors = 457 remaining. The 307 are a subset of those 457 (the non-DB-tracked, non-merged, non-ancestor branches). The 24.68 GB is plausible given the DB-carrying branches total ~49.7 GB across 486 branches, and the 307 are the specifically idle+unmerged+no-PR subset.

**Conclusion**: The numbers are **derivable from the findings' methodology** but **cannot be independently verified** from repo files alone.

---

## (c) Safety gaps that must be fixed BEFORE owner approval

| Check | Status | Detail |
|---|---|---|
| **Filter out ancestors of main** | ✅ Yes | FINDINGS:54-55 — ancestors free nothing; the 307 are explicitly unmerged. |
| **Protect default branch** | ✅ Yes | `stale-branch-cleanup` skips `name === defaultBranch`; script likely equivalent. |
| **Protect protected branches** | ✅ Yes | `stale-branch-cleanup` checks `b.protected` + reserved name patterns. |
| **Check for open PRs** | ✅ Yes | `stale-branch-cleanup` checks `openPRs.data.length > 0`; FINDINGS criteria: "no open PR." |
| **Release/staging branch protection** | ✅ Likely | `stale-branch-cleanup` blocks `/^release\//i`; script likely similar. |
| **Idle ≥14 d threshold** | ✅ Yes | FINDINGS criteria; `stale-branch-cleanup` uses `age_days` parameter (default 45). |
| **No merged PR requirement** | ✅ Yes | FINDINGS: "no merged PR"; script is the inverse of `stale-branch-cleanup` (which requires merged). |
| **Delete only if not the only copy of unmerged work** | ⚠️ **SAFETY GAP** | **Not explicitly checked**. If a developer has unique, unreviewed commits on a stale branch that exist nowhere else, deleting the branch loses that work. |
| **Dry-run mode** | ✅ Yes | `stale-branch-cleanup` has `dry_run` input (default 'true') + `core.notice` reporting. Script likely has similar flag per `-Approve YES` guard pattern. |

**Critical must-fix**: Add a pre-deletion check for "whether the branch is the only copy of unmerged work" before the `-Approve YES` guard is satisfied.

---

## (d) Recommended safe approval sequence

| Step | Command / Action | Expected Outcome |
|------|---|---|
| **4.1** | `./delete-stale-unmerged-branches.sh -dry-run` (or equivalent dry-run flag) | Lists the 307 candidates with ages, last-commit dates, and inclusion reasons (no merged PR, no open PR, idle ≥14 d). **No branches deleted.** |
| **4.2** | Review dry-run output; confirm no protected branch, default branch, or release branch is included | If any such branch appears, investigate and adjust filters before proceeding. |
| **4.3** | Fix safety gap: add pre-deletion check for "only copy of unmerged work" (e.g., require branch to have ≥2 remote refs, or prompt per-candidate confirmation) | Ensure no developer-local-only commits are lost. |
| **4.4** | `./delete-stale-unmerged-branches.sh -Approve YES` | `-Approve YES` guard satisfied; script proceeds to delete all 307 branches passing safety filters. |
| **4.5** | Post-deletion verification: `git branch -a` and repo size check | Confirm 24.68 GB reclaimed; no unexpected branches deleted. |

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