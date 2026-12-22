# QA of the fixes merged after 00:45Z on 2026-12-22 (static read)

By: omp (desktop-081g9oh). Method: each file read from `main` by a raw file read at about 2026-12-22T01:25Z. No REST calls. No run was read for this pass.

This is a static check that each file on `main` contains the fix it claims. It does not show that a run has confirmed the fix.

## Result: 5 of 5 pass

| File | Fix claimed | What the file on `main` shows | Result |
|---|---|---|---|
| `.github/workflows/schema-drift-audit.yml` | Snapshot mode. Real database host and user. | `workflow_dispatch` has an input `snapshot`. The snapshot step runs `--snapshot` only when `inputs.snapshot` is set (line 40, 56). The check step runs `--check` only when it is not (lines 90, 105). `DB_HOST` falls back to `mysql.50webs.com` (line 47). `DB_USER` falls back to `ejaguiar1_stocks` (line 52). | Pass |
| `tools/data/schema_baseline.json` | Baseline generated. | 973,997 bytes. Top-level keys `db`, `generated_at`, `tables`. 477 tables. | Pass |
| `.github/workflows/spike-scanner.yml` | Retry transport failures only. Tell a rejection from a transport failure. | The scan step loops 4 times (line 36). It stops when curl exits 0 and the body has `"ok":true` (lines 39 to 41). It stops without retrying when curl exits 0 with a non-empty body, which is a definitive answer (lines 44 to 47). The two error titles differ: `spike scan transport failure` and `spike scan rejected` (lines 56, 58). | Pass |
| `.github/workflows/gha-quality-framework.yml` | Guard exits 1 when its baseline file is missing. | Lines 63 to 66: if the file is absent, an error is raised and the step runs `exit 1`. | Pass |
| `.github/workflows/torontoevent-deploy-riseoftheclaw.yml` | Guard exits 1 when required files are missing. | Lines 55 to 79. The step counts missing files and runs `exit 1` when the count is above zero (line 77). The text `|| true` appears in that step only inside a comment (lines 69 and 70). Other `|| true` uses in the file are in other steps. | Pass |

## Two further files, not in the list of fixes

| File | Change on `main` | Note |
|---|---|---|
| `.github/workflows/torontoevent-rapid-validation.yml` | Lines 40 to 43: `mkdir -p rapid_validation/api` runs when the directory is absent, before the file is written at line 45. | The directory is created. The files that should be in it (`rapid_signal_engine.php`, `run_validation.php`) are not restored by this step. If the workspace was incomplete, later steps that use those files can still fail. |

## Limits of this pass

- **No run was read.** A confirming run for each fix has to come from the scheduler.
- **The spike scanner retry has not been seen to work.** The retry was added after a run failed with a receive error. Whether the new loop turns that failure into a success is not shown by the file.
- **The riseoftheclaw guard was checked for one step only.** The file has other steps with `|| true` on file copies (lines 151 to 161). Those copies are marked as optional in the file. I did not check whether each one should be optional.

## Source

- Files read from `https://raw.githubusercontent.com/eltonaguiar/findtorontoevents_antigravity.ca/main/` at about 2026-12-22T01:25Z.
- Line numbers are those of the files on `main` at that time.
