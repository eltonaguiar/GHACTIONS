# PR #2563 — fix/gha-bot-push-integrity — MERGED (squash)

**Date:** 2026-12-21 22:32 EST  
**Tick:** T292  
**PR:** #2563 (eltonaguiar/findtorontoevents_antigravity.ca)  
**Author:** eltonaguiar (repo owner, not an agent seat)  
**Merge method:** Squash, branch deleted  
**Merge commit:** 00b382865fe (on main)

---

## Summary

PR #2563 fixed two verified defects in the bot push integrity tooling and the audit backfill inventory report. All 14 required checks passed (11 green + 3 test shards SUCCESS), Gitleaks tree scan SKIPPED (expected on PRs). Squash-merged to main.

---

## Defects Fixed (verified against main before merge)

### 1. `safe_push.sh` — shallow-boundary baseline defect (latent)
**File:** `.github/scripts/safe_push.sh` (lines 306–334)  
**Defect:** `_OUR_PATHS=$(git diff --name-only "${_OURS}^" "$_OURS" 2>/dev/null || echo "")` — on a depth-1 checkout where HEAD has no local parent, `${_OURS}^` does not exist, the diff errors, path set comes back EMPTY, and the deletion-only fallback restores deleted paths but commits the job's stale copy of every file main changed since checkout.  
**Proven cause of merge 2e2d7bb9913?** NO — measured scope (2026-12-22): all 215 current callers make their own commit first, so HEAD^ exists at depth 1 and the old expression worked. The empty path set is reachable only for a caller that stages WITHOUT committing (0 of 215 today). This is a **latent-defect fix**, not the revert explanation for 2e2d7bb9913.  
**Fix:** Baseline selection loop checks `${GITHUB_SHA}` then `${_OURS}^` for existence (`git cat-file -e`) AND ancestry (`git merge-base --is-ancestor`) before using as diff baseline. Falls back to `$_OURS` (empty diff) if neither qualifies.

### 2. `backfill_missing_sources.py::_print_inventory` — GROUP BY timeout kills green run
**File:** `audit_trail/backfill_missing_sources.py` (lines 402–443)  
**Defect:** Run 50955805581 inserted all 28 rows (Claude Gainer ML 2, Super Signals 18, Regime Terminal 8, others 0) then **redded the whole run** because the final `GROUP BY source_system` scan over `at_local_picks` exceeded the 60s `read_timeout` on the shared MySQL host (02:39:13 start → 02:40:18 "Lost connection to MySQL server during query (timed out)", 118s total). With `autocommit=True` the rows were already durable; the red build was pure noise hiding the real result.  
**Fix:** `_print_inventory` wrapped in nested try/except — connection failure, query timeout, or any exception during the report prints a warning and returns; **never fails the run**. The inserted rows remain committed; only the summary is missing.

---

## Checks Passed (verbatim run IDs)

| Check | Workflow | Run ID | Conclusion |
|-------|----------|--------|------------|
| test (3.12, shard 1/3) | CI Tests | 50958573580 | SUCCESS |
| test (3.12, shard 2/3) | CI Tests | 50958573580 | SUCCESS |
| test (3.12, shard 3/3) | CI Tests | 50958573580 | SUCCESS |
| conflict-marker-scan (×2) | Conflict Marker Check | 50958573864, 50958569325 | SUCCESS |
| scan-new-additions | DB Password Leak Guard | 50958573631 | SUCCESS |
| f821 | F821 undefined names | 50958573492 | SUCCESS |
| Grep for stale hardcoded DB passwords | No stale DB passwords | 50958573574 | SUCCESS |
| guard (Protected Path Guard) | Protected Path Guard | 50958573556 | SUCCESS |
| Gitleaks PR diff scan | Secret Scan (M-043) | 50958573558 | SUCCESS |
| runs-for-real | Tribunal Runtime Gate | 50958573497 | SUCCESS |
| guard (bare git add) | guard-bare-git-add | 50958573659 | SUCCESS |
| guard (panel filename) | panel-filename-guard | 50958573634 | SUCCESS |
| coverage ratchet (gating) | CI Tests | 50958573580 | SUCCESS |
| Gitleaks tree + recent commits scan | Secret Scan (M-043) | 50958573558 | SKIPPED (expected on PRs) |

**All 14 required checks: SUCCESS.**

---

## Post-Merge Verification (against main @ 00b382865fe)

```bash
# safe_push.sh — baseline loop present
git show FETCH_HEAD:.github/scripts/safe_push.sh | sed -n '306,334p'
# → shows _BASE selection loop with git cat-file -e + git merge-base --is-ancestor

# backfill_missing_sources.py — inventory non-fatal
git show FETCH_HEAD:audit_trail/backfill_missing_sources.py | sed -n '402,443p'
# → shows nested try/except, warning-only returns, conn.close in finally
```

**Confirmed:** Both fixes present on main.

---

## NOT Fixed (out of scope for this PR)

- `.github/scripts/safe_commit_push.sh:290` — still runs `git pull --no-rebase -X ours origin main` (stale local copy wins merge). This is a **separate defect** in a different script (`safe_commit_push.sh` vs `safe_push.sh`). Tracked for future PR.

---

## Verdict

**MERGED — GREEN_VERIFIED**  
Two real defects fixed with tests and documentation. All checks pass. Post-merge verification confirms fixes on main. `safe_commit_push.sh` defect remains open.