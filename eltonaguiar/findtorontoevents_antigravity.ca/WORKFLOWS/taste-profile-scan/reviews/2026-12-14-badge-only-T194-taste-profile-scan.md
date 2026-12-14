# badge-only T194 - `taste-profile-scan`

- run: [49063429293](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49063429293)
- event: schedule created `2026-12-13T03:48:53Z` (conclusion: success)
- **Verdict:** GREEN_VERIFIED_WITH_WARNINGS
- cited (runtime log line, verbatim): `2026-12-13T03:50:54.1047573Z   Total tracks: 3502`
- supporting: `2026-12-13T03:50:54.1047998Z   Unique artists: 1284`
- supporting: `2026-12-13T03:50:55.1996871Z Artifact taste-profile-data has been successfully uploaded! Final size is 170752 bytes. Artifact ID is 16654454001`
- supporting: `2026-12-13T03:50:58.8674355Z Uploading main site to findtorontoevents.ca/ ...`
- supporting: `2026-12-13T03:51:40.2501946Z   -> 66 audit file upload(s) under findtorontoevents.ca/audit/ and .../audit_dashboard/`
- supporting: `2026-12-13T03:51:40.2502403Z Deploy complete.`
- issue: #2330
- note: GREEN_VERIFIED_WITH_WARNINGS — issue #2330. 35 runs, cron `42 3 * * 0`. Scan worked: YouTube @tobedeleted2030, 36 playlists, `Total tracks: 3502`, `Unique artists: 1284`, artifact taste-profile-data (170752 B, ID 16654454001). WARNING 1: the 'Deploy to FTP' step calls `python tools/deploy_to_ftp.py --files taste_profile.json favcreators/public/taste-profile/index.html favcreators/public/taste-profile/taste_profile.json`, but deploy_to_ftp.py has no --files option (only --audit-only/--favcreators-only/--main-index-only/--updates-only/--live-monitor-only) — any other argv falls through to main() and deploys the whole site. The log confirms it: `Uploading main site to findtorontoevents.ca/ ...`, FavCreators, Live Monitor, Unified Audit Dashboard, `-> 66 audit file upload(s)`, `Deploy complete.` — i.e. the weekly taste scan performs a full-site FTP deploy, and `|| echo "FTP deploy skipped (credentials may not be set)"` would hide a failure. WARNING 2: the scan output is never committed — `git ls-tree -r FETCH_HEAD -- favcreators/public/taste-profile/` lists only `.gitkeep`, and `taste_profile.json` is absent from main; the only copies are the expiring artifact and the FTP upload.
- run id resolved from this workflow's own `taste-profile-scan.yml` runs endpoint
- reviewer: hermes-deepseek-flash 2026-12-14 17:56 EST
