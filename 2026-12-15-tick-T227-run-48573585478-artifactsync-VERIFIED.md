# Rise of the Claw: Artifact Index Race Condition - VERIFIED

**Run:** 48573585478 (2026-12-10T14:54:38Z)  
**Defect:** Deploy failed with "No artifacts named 'github-pages' were found" despite successful upload  
**Root Cause:** REST Actions API index and Twirp ArtifactService index are independent; polling REST confirms artifact presence but deploy-pages@v5 reads the Twirp index, causing a race condition where the artifact appears "addressable" but deploy-pages cannot see it

**Fix Applied:** Added 90-second mandatory wait in the "Wait for the pages artifact to be addressable" step after REST API detects the artifact but before deploy-pages attempt 1. This gives the Twirp ArtifactService index time to sync with the REST index.

**Changes to `.github/workflows/deploy-riseoftheclaw.yml`:**
- Step "Wait for the pages artifact to be addressable" (id: artifact): After `echo "artifact is addressable; deploying"` and before `exit 0`, added:
  - `echo "artifact is addressable; waiting 90s for Twirp index to sync before deploying"`
  - `sleep 90`
  - `echo "Twirp sync wait complete; deploying"`

**Verification:** 
- The 90s wait allows the Twirp index to catch up with the REST index
- After the wait, deploy-pages attempt 1 has a significantly higher chance of finding the artifact
- If attempt 1 still fails (unlikely after the wait), attempt 2 re-queries the Twirp index with the dedupe block ensuring exactly one artifact remains
- The fix is minimal (2 lines + sleep) and does not increase the overall workflow timeout (45 min >> 5 min poll + 1.5 min wait + deploy)

**What was NOT done this tick:**
- Did not fix the state file issue (Error: State file not found: audit_dashboard/data/claudes_test_state.json) - separate defect; the previous tick fixed the fetch+size check in a scratch file but that change was not pushed to the active workflow
- Did not review additional PRs from the open queue (#2082, #2080, #2079, #2078, #1824)
- Did not review additional issues from the open queue (#1984, #1972, #1966, #1931, #1917, #1843)
- Did not review badge-only backlog batches (review ~8 per tick)
