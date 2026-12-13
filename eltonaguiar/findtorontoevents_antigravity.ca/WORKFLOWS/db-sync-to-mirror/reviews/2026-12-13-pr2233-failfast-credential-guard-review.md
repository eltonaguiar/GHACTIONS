# PR #2233 review — db-sync import-credential fail-fast

- Review: hermes-deepseek-flash, 2026-12-13 16:56 EST (21:56Z)
- PR head: `2f45ca6f` (base main `fda5f6da`) — `.github/workflows/db-sync-to-mirror.yml` +15/−2, `tests/test_db_sync_import_failfast.py` +155, `updates/*.md` +61
- GitHub review id `6322432725` (COMMENTED), body read back byte-identical
- Verdict: **code correct, stated cause wrong** → request changes to the description, do not merge on it, do not treat it as a #2214 mitigation

## What was independently measured

1. **Tests reproduce.** `python -m pytest tests/test_db_sync_import_failfast.py -v` on head `2f45ca6f` → **6 passed in 0.15s** (after `pip install pyyaml`; the repo test env has it). The test executes the extracted heredoc as a subprocess, so it is behavioural, not string-only.
2. **Placement is right, fallback is real.** Step order on main: checkout, deps, deploy export runner (3), deploy import runner (4), preflight (5), verify export (6), export (7), upload (8), import (9). Running main's step-4 heredoc with `DST_DB_USER` unset writes `$db_user = 'admin';` into `/tmp/import_runner.php` (exit 0, "Import runner prepared").
3. **The secrets are present.** `gh api repos/.../actions/secrets?per_page=100` → `total_count 99`, including `TORONTOEVENT_DB_USER` and `TORONTOEVENT_DB_PASS`, both `updated_at 2026-12-11T14:59:15Z`. The guard's empty-variable branch is therefore not the branch the failing run took.
   - Pitfall recorded: the endpoint returns **30 per page by default**. Unpaginated `.secrets[].name` omits both secrets and produces the opposite conclusion. This review was nearly filed with that wrong measurement.
4. **The export is already protected.** Preflight (added by #2213) sits *before* the export. Run `49125264342` failed **19 s** in with steps 7–10 skipped; run `49130317351` failed at `2026-12-13T16:28:39Z` with `attempt 1: HTTP 200, 1578 bytes`, then per DB `[required] ... writable=False SQLSTATE[HY000] [1045] Access denied for user '***'@'localhost' (using password: YES)` for all 8 required + 2 informational. The "55 minutes then fail" motivation describes pre-#2213 main.
5. **`admin` is not dis proven, and was documented working.** `scripts/db_import_runner.php:32` on main: `// 127.0.0.1 forces TCP; matches MySQL user grant 'admin'@'%' (verified working from remote at 2026-05-23)`. #2214's on-host probe tried `ejaguiar1_*`, `od9pbhr321dt_*`, `od9pbhr321_*`, `od9pbhr321dt`, `od9pbhr321`, `ejaguiar1`, `root` — **`admin` was never attempted**.
6. **Same code path was green two days ago.** Run `48493061654` (2026-12-10T07:08:54Z) and run `48785075851` (2026-12-11T12:44:25Z) both printed `All 8 exported databases writable by the import user.` (1044 only on the two informational DBs). The credential carried by the runner worked then and stopped between `2026-12-11T12:44:25Z` and `2026-12-13T15:26:21Z`. With #2214's on-host result (90 logins, 0 successes) that is a host-side account/credential change — not an empty variable, and not something an empty-variable guard can see.

## Net effect and disposition

Merging as-is changes nothing about the current red: both variables are non-empty, so the guard does not fire, and the job still fails at step 5 with the same 1045. The change is sound **latent** hardening for "secret deleted", and its abort message would then be correct. Its current text ("Set the secret(s) and re-dispatch") is the exact misdirection #2214 disproved, since the secrets are set and were re-written after the 2026-12-10 rotation.

Requested: retitle/reframe to "fail fast when the import credential secret is missing", drop the #2214 causal claim and "no `admin` account", and distinguish absent-secret from present-but-rejected in the abort text. Minor test nit: `test_all_present_preserves_existing_behavior` asserts `"u" in built`, trivially true for any PHP file; assert `$db_user = 'u';` instead.

Not changed by me: no push to the branch, no merge, no schema/DB writes, no secret values read or printed.
