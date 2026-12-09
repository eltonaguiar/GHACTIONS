# verified-pilot-daily — CONDITION (corrected)

**Final classification: CONDITION** (was HARDEN in prior F3 stub — changed, marker claim retracted)

## Retraction
Prior F3 stub claimed merge-conflict markers (left-angle HEAD / right-angle separator lines) in this YAML. **FALSE on main snapshot**: local re-check 2026-12-09, targeted `Select-String` for the literal marker pattern on `.github/workflows/verified-pilot-daily.yml` = 0 hits. No marker removal needed.

## Corrected YAML facts (`.github/workflows/verified-pilot-daily.yml`, 100 lines)
- Name: `Verified pilot daily`; cron `"53 6 * * *"` (daily 06:53 UTC) + `workflow_dispatch`
- Concurrency: group `verified-pilot-daily`, `cancel-in-progress: false`
- Permissions: `contents: write`; job timeout 25 min, `ubuntu-latest`
- Setup-python@v6 with `cache: 'pip'`, `cache-dependency-path: requirements.txt` (only `cache: 'pip'` in this batch)
- Actions pinned consistently: checkout@v6, setup-python@v6, upload-artifact@v6 — no mixed v6/v7 as prior stub claimed
- No `continue-on-error` anywhere (coe=0)
- Runs `tools/run_verified_pilots_daily.py`, `tools/strategy_admissibility_report.py --write`; commits via `safe_push.sh`; line 88 runs `assert_no_conflict_markers.sh || exit 1` before commit
- Masking surface: 13× `git add ... || true` (lines 75–87, staging only); artifact upload `if-no-files-found: ignore`

## Evidence
- CSV `deep_dive_joined_2026-12-09.csv`: Q4, CONDITION, 8 runs, 0.0% failure, avg 2.1 min, verdict `GREEN_VERIFIED`, max_timeout 25, coe 0, cache_pip True.
- GitHub runs: **unverified this pass** — one probe `runs?per_page=2` 2026-12-09T10:22Z returned 403 rate-limit (reset 10:44Z); stopped per quota rule. Prior run claims not rechecked.
- CONDITION (not CLEAN) only for the `git add || true` + `if-no-files-found: ignore` masking surface: a pilot step that emits nothing would still commit green/no-op.

## Draft fix
1. After `Run verified pilots`, assert expected outputs exist/non-empty (e.g. `reports/verified_pilots_daily_latest.json`, faber positions) else `::error` + exit 1.
2. Replace blanket `git add || true` with explicit per-file missing-file `::warning` naming skipped paths.
3. Change artifact `if-no-files-found: ignore` → `warn`.
