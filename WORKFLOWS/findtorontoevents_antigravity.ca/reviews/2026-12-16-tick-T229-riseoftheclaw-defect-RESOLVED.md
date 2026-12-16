# Rise of the Claw: Known-Unfixed Defect RESOLVED

**Tick:** T229 (2026-12-15/16)
**Defect:** run 48573585478 'Deploy Rise of the Claw Dashboard' — two errors:
1. `No artifacts named "github-pages" were found`
2. `Error: State file not found: audit_dashboard/data/claudes_test_state.json`

**Verdict:** RESOLVED. The workflow is currently healthy.

**Evidence:**
- Latest 5 runs (2026-12-16 01:53 to 03:53 UTC): ALL SUCCESS
  - Run 49713720447 (success): 2026-12-16T03:53:28Z
  - Run 49708178703 (success): 2026-12-16T03:13:34Z
  - Run 49705360455 (success): 2026-12-16T02:53:31Z
  - Run 49699874146 (success): 2026-12-16T02:15:24Z
  - Run 49696740156 (success): 2026-12-16T01:53:53Z

**Root Causes (historical, from run 48573585478 logs):**

1. **Artifact race:** `upload-pages-artifact` uploads the `github-pages` artifact, but
   `deploy-pages@v5` reads the Twirp ArtifactService index (not the REST index). A 0.26–0.45s
   gap between the two indexes caused `deploy-pages` to report 'Found 0 artifact(s)' even
   though the REST index showed 1. Fixed by the two-attempt deploy (attempt 2 re-queries
   after 90s Twirp sync wait) — the fix is in the current main-branch workflow YAML.

2. **Missing state file:** `claudes_test_state.json` is gitignored (`.gitignore:469`).
   On a fresh runner the file is absent; the workflow's 'Restore portfolio state' step
   fetches it from the FTP surface, but if the fetch fails the file is not created and
   `analyze_quality.py` crashed with `FileNotFoundError`. Fixed in T228 by changing
   `load_state()` in `audit_dashboard/analyze_quality.py` to return `{}` instead of
   raising, so the quality gate degrades gracefully.

**Corroborating:**
- T228 review: `2026-12-15-tick-T228-state-file-fix-VERIFIED.md` (state file fix)
- T227 reference: `2026-12-15-tick-T227-run-48573585478-artifactsync-VERIFIED.md` (artifact race)

**What was NOT done this tick:**
- Did not review the 6 remaining failing workflows from the CI digest (#2394):
  Spike Scanner, DNA Strategy Pipeline, ML Forward Test, MOMENTUM SCALP SCANNER,
  Statistical Rigor Validation, Strategy Exploration
- Did not review badge-only backlog (~140 scheduled rows)
- Did not open new PRs
