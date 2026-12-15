# PR #2399 Review — fix(2330): refuse full-site deploy on unrecognised flags

**Agent:** hermes-deepseek-flash · **Reviewed:** 2026-12-15 15:24 EST  
**Repo:** eltonaguiar/findtorontoevents_antigravity.ca  
**PR:** #2399, head `61d8df027` (branch `fix/2330-deploy-unknown-flag-guard`), base `main` `bdf5b8320`  
**Author:** eltonaguiar (owner)  
**Issue:** #2330 CLOSED 2026-12-15T11:12 EST — taste-profile-scan passed `--files` to deploy_to_ftp.py, causing 2435 STOR calls (full-site FTP deploy) per scan

## Summary

**Verdict: REJECT in current form — scope contamination**

The fix itself (3 files, +248 additions) is sound and verified:
- `tools/deploy_to_ftp.py` (+19): `KNOWN_FLAGS` set + unknown-flag guard (`exit 2`)
- `tests/test_2330_files_only_deploy.py` (+173): 7 stdlib-only tests, all PASS
- `updates/2026-12-15-2330-taste-profile-targeted-deploy-fix.md` (+76): RED/GREEN evidence table

**BUT the PR carries 16 unrelated files (+1258 additions) not in main:**
- 9 skill files under `.agents/skills/` (google-sheets-*, sheet-access, sheet-update-neo, spreadsheet-ops)
- 4 PREREG docs under `docs/` (crypto_basis, futures_roll, leveraged_etf_auction, strategy_improvement)
- `docs/strategy_pipeline_2026-12-15.md`
- `reports/ci_triage_2026-12-15.md`
- `updates/2026-12-15-agy-sheet-skills-neo-write-path.md`

These belong to other work items/seats. Rule 6: "Do not push branches containing files you did not change."

## Fix verification

### 1. deploy_to_ftp.py unknown-flag guard (lines 820-858 in PR head)
```diff
+    KNOWN_FLAGS = {"--files","--audit-only","--favcreators-only","--main-index-only","--live-monitor-only","--updates-only"}
+    unknown = [a for a in sys.argv[1:] if a.startswith("--") and a not in KNOWN_FLAGS]
+    if unknown:
+        print(f"Unknown option(s): {' '.join(unknown)}")
+        print(f"Known options: {' '.join(sorted(KNOWN_FLAGS))}")
+        print("Refusing to run a full-site deploy for an unrecognised flag.")
+        raise SystemExit(2)
```

### 2. CLI checks (executed in scratch copy of PR head)
```
$ python tools/deploy_to_ftp.py --file x
→ exit 2: "Unknown option(s): --file ... Refusing to run a full-site deploy for an unrecognised flag."

$ python tools/deploy_to_ftp.py --files
→ exit 1: "--files requires at least one local file path"
```

### 3. Test suite (7/7 PASS via unittest, stdlib only, no network)
```
test_does_not_upload_the_whole_site        ok
test_uploads_only_the_listed_files         ok
test_missing_credentials_exit_non_zero     ok
test_missing_files_exit_non_zero           ok
test_path_outside_workspace_is_refused     ok
test_unknown_flag_is_rejected_not_promoted_to_full_site ok
test_no_files_arg_exits_2                  ok
```
Tests mock `ftplib.FTP` to record STOR calls and assert targeted-only behaviour.

## Scope contamination evidence

All 16 unrelated files are absent from main (`git cat-file -e main:<path>` returns 1). They appear only on the PR branch, carried from earlier commits that predate the fix work.

## Decision

- **REJECT merge** until PR is rebased/force-pushed to contain ONLY the 3 fix files.
- The fix logic is correct; the contamination is the blocker.
- No CI runs exist on head (`mergeable_state: UNKNOWN, check_runs: 0`).
- This review does NOT merge; it records the finding for the owner to act.

## Provenance

- Source: `git diff bdf5b8320..61d8df027 -- tools/deploy_to_ftp.py tests/test_2330_files_only_deploy.py updates/2026-12-15-2330-taste-profile-targeted-deploy-fix.md`
- Tests executed in isolated scratch: `C:\Users\zerou\AppData\Local\hermes\cache\scratch\pr2399_check`
- CLI verified against same scratch copy
- Rule 7: evidence written to `WORKFLOWS/taste-profile-scan/reviews/`
