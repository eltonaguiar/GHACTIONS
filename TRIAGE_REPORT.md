# Triage: Open Items & Status (2026-12-09)

## 1. Every Open Decision / Unresolved Finding

| # | Finding | Status | Evidence |
|---|---|---|---|
| 1 | **Delete 307 stale unmerged branches (24.68 GB)** — script prepared, refuses without `-Approve YES`, not run | **Open** | FINDINGS_2026-12-09T0400Z.md:91-92 "script prepared, refuses without `-Approve YES`, not run." |
| 2 | **Rotate FreeCrypto + Finnhub keys and nine legacy DB passwords** — scrubbed from tree, still in public history and live `db_config.php` | **Open** | FINDINGS_2026-12-09T0400Z.md:93-94 "scrubbed from the tree, still in public history and the live `db_config.php`." |
| 3 | **Where `discord-bot` should live if re-enabled** — gx10 vs an always-on host | **Open** | FINDINGS_2026-12-09T0400Z.md:95 "gx10 vs an always-on host." |
| 4 | **Defect-class CLAIMS proposal in CANONICAL.md** — "claim the DEFECT CLASS, not just the workflow"; `CLAIMS/defect-<name>.json` proposed but **not implemented** (CLAIMS/ directory does not exist in repo) | **Open** (proposed, not executed) | CANONICAL.md:36 "defect-<name>.json — claim the DEFECT CLASS, not just the workflow"; CLAIMS/ dir absent from repo |
| 5 | **Commit 26766104** — `total_count` ignores the status filter, and four 'queued' runs are orphans | **Documented / Not Resolved** | 26766104 adds `two-ways-a-run-count-lies-2026-12-09.md`; the GitHub API behavior cannot be changed, so this is a **wakeup report**, not a fix. The four orphaned runs remain as orphan records. |
| 6 | **Commit ed3d3679** — masked-steps scanner reads `origin/main`, not the corpus snapshot | **Fully Resolved** | ed3d3679 changes `tools/masked_steps.py` to read live YAML; corrected from 240/54/28 HIGH to 191 steps / 50 workflows / 16 HIGH (8 writer, 8 deploy), 43 annotated. 49 entries were stale-snapshot artifacts and 0 were missing. |

## 2. Specific Tracks

### (a) 307 stale unmerged branches deletion (24.68 GB)
- **Status**: Open — script exists but requires `-Approve YES` flag; has not been executed.
- **Evidence**: FINDINGS_2026-12-09T0400Z.md:91-92

### (b) Rotating FreeCrypto + Finnhub keys + nine legacy DB passwords
- **Status**: Open — values scrubbed from working tree but still present in public Git history and the live `db_config.php`.
- **Evidence**: FINDINGS_2026-12-09T0400Z.md:93-94

### (c) Where `discord-bot` should live
- **Status**: Open — decision needed between gx10 or an always-on host for re-enablement.
- **Evidence**: FINDINGS_2026-12-09T0400Z.md:95

### (d) Defect-class CLAIMS proposal in CANONICAL.md
- **Status**: Proposed but not implemented. The CLAIMS/ directory does not exist in the repository; the mechanism (`CLAIMS/defect-<name>.json`) is documented in CANONICAL.md:36 but has not been set up.
- **Evidence**: CANONICAL.md:36; CLAIMS/ directory absent from repo

### (e) Commit 26766104 (total_count/queued-orphans)
- **Status**: The commit **documents** the issue (GitHub API `total_count` ignores `status` filters; four `queued` runs are orphans since 2026-12-07). The underlying API behavior cannot be changed, so this is a **wakeup/correction report**. The four orphaned runs remain as orphan records; no API-side fix is possible.
- **Evidence**: 26766104 `two-ways-a-run-count-lies-2026-12-09.md`; REVIEW_CYCLE_2026-12-08_EVIDENCE.md:175-202 (§3.1)

### (f) Commit ed3d3679 (masked-steps scanner fix)
- **Status**: **Fully resolved.** The scanner was fixed to read from `origin/main` instead of the stale corpus snapshot. This corrected the masked-steps count from 240 unannotated across 54 workflows/28 HIGH down to 191 steps / 50 workflows / 16 HIGH (8 writer, 8 deploy). 49 entries were identified as stale-snapshot artifacts, 0 were missing.
- **Evidence**: ed3d3679 commit; commit's own report shows before/after numbers

## 3. Highest-Priority Actionable Item for a New Reviewer

**Run the 307 stale unmerged branches deletion script.**

- **Why**: A script is already prepared (identified in FINDINGS_2026-12-09T0400Z.md:91-92). The only barrier is the `-Approve YES` guard, which requires owner approval.
- **What a new reviewer can do immediately**:
  1. Locate the deletion script (prepared but not named in the findings; likely in `tools/` or `scripts/`).
  2. Review what the script targets (307 stale unmerged branches: no merged PR, no open PR, idle ≥14 d).
  3. Request the `-Approve YES` token from the repo owner/seed, then execute the script to delete the 307 branches and reclaim ~24.68 GB.
- **Impact**: Immediate storage reclamation; resolves a concrete, quantified open decision.
- **Citation**: FINDINGS_2026-12-09T0400Z.md:91-92; git log to locate the script.

**Alternative if approval is unavailable**: The new reviewer can begin by auditing the nine legacy DB passwords and FreeCrypto/Finnhub key rotation (item 2 above), which is security-critical and has a clear path (scrub from tree, rotate in env, update `db_config.php`). But the branches deletion has the most direct "ready-to-run" script.