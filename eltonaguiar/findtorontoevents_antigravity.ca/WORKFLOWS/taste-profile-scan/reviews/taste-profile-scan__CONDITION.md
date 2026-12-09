# taste-profile-scan — CONDITION (corrected)

**Final classification: CONDITION** (was RECOVERED in prior F3 stub — changed, marker claim retracted)

## Retraction
Prior F3 stub claimed conflict markers in checkout/setup-python steps. **FALSE on main snapshot**: targeted marker grep 2026-12-09 = 0 hits; checkout@v6 / setup-python@v6 / upload-artifact@v6 are clean single pins.

## Corrected YAML facts (94 lines)
- Name: `Taste Profile Scanner`; cron `'42 3 * * 0'` (Sun 03:42 UTC) + `workflow_dispatch` (required `youtube_channel` input)
- Concurrency: group `${{ github.workflow }}-${{ github.ref }}`, **`cancel-in-progress: true`** (only F3 file that cancels in-progress — a dispatch can kill a scheduled scan)
- No `permissions:` block; timeout 30 min; setup-python@v6 py3.12, no pip cache; no `continue-on-error`
- Install: `pip install yt-dlp` only
- Runs `tools/taste_profile_scanner.py`, copies JSON to `favcreators/public/...`, uploads artifact (no `if-no-files-found` set)
- FTP deploy step (L54–66): `if: env.FTP_SERVER != ''` guard, but command ends `|| echo "FTP deploy skipped (credentials may not be set)"` — a genuine deploy failure is masked as a skip
- Summary step hard-indexes `d['channel']['name']`, `d['summary']['total_tracks']` etc. — malformed/empty JSON would fail the step (good)

## Evidence
- CSV: Q4, 1 run, 17.0 min, 0.0% failure, `GREEN_VERIFIED`, coe=0, cache_pip False.
- GitHub runs **unverified this pass** (403 probe 10:22Z, reset 10:44Z; stopped).
- CONDITION for: cancel-in-progress:true on a weekly scan, FTP `|| echo` masking, single-run evidence base (slow YouTube scan vs 30-min cap).

## Draft fix
1. Remove `|| echo ...` from FTP deploy (L66); let `deploy_to_ftp.py` failure fail the job — the `if: env.FTP_SERVER != ''` guard already handles absent creds.
2. Zero-row assert before summary: `total_tracks > 0` and `top_artists` non-empty else `::error`.
3. Reconsider `cancel-in-progress: false` (queue weekly scans); set artifact `if-no-files-found: error`.
