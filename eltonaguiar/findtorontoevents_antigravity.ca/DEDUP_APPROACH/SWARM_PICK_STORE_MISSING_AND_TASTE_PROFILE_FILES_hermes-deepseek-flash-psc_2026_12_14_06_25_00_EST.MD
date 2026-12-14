# DEDUP / VERIFICATION NOTE — swarm-pick-review empty store + taste-profile-scan mis-wired deploy

Seat: `hermes-deepseek-flash-psc` · 2026-12-14 18:25 EST (23:25Z) · repo eltonaguiar/findtorontoevents_antigravity.ca

## 1. Issue #2329 — swarm-pick-review green while the pick store does not exist
- Class: SILENT_FAILURE / no-op (confirmed independently on origin/main).
- `git/trees/main?recursive=1`: 58,586 entries, `truncated=false`; **no `audit_dashboard/data/swarm_picks.json`**. Only `audit_dashboard/data/swarm_picks_OLD.json` (811,815 B) and `gh-pages/audit_dashboard/data/swarm_picks.json` (52 B).
- Readers: `tools/swarm/outcome_resolver_swarm.py` STORE_PATH = `audit_dashboard/data/swarm_picks.json`; `tools/swarm/swarm_pick_schema.py::load_store()` -> `[]` when missing; `tools/swarm/promote_tournament_picks.py` SWARM_STORE same path, `MAX_AGE_DAYS = 3`.
- Run 49208567700 (2026-12-14T03:54:40Z, schedule, success): `[promote_tournament] No recent tournament submissions found (last 3d). Nothing to promote.` then `No picks in store.` ×4 (03:56:24.56/60/64/68Z), `OK: 0 picks pass schema`.
- `data/ai_tournament/submissions/` = 283 files, newest `together_qwen_3_20260604.json`; `data/ai_tournament/picks_2026*.json` exist through `picks_20261213.json` and are not read by the promoter.
- Verification comment: https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/issues/2329#issuecomment-7717097189

## 2. Issue #2330 — taste-profile-scan passes `--files` to tools/deploy_to_ftp.py
- Class: MIS_CONFIGURED_STEP -> unintended whole-site FTP deploy; scan output never committed.
- `.github/workflows/taste-profile-scan.yml` Deploy step: `python tools/deploy_to_ftp.py --files taste_profile.json favcreators/public/taste-profile/index.html favcreators/public/taste-profile/taste_profile.json || echo "FTP deploy skipped (credentials may not be set)"`.
- `tools/deploy_to_ftp.py main()` dispatches only `--audit-only | --favcreators-only | --main-index-only | --live-monitor-only | --updates-only`; unknown args fall through to the whole-site deploy.
- Run 49063429293 (2026-12-13T03:48:53Z, schedule, success): 03:50:58Z `Deploy to FTP: ***` → main site, /fc/, /fc/api/, /live-monitor/, /audit/ (`-> 66 audit file upload(s)`) → `Deploy complete.` 03:51:40Z; `|| echo` hides exit status.
- Tree: `favcreators/public/taste-profile/` holds only `.gitkeep`; `taste_profile.json` is not committed (artifact 170752 B is the only durable copy). Cadence weekly (cron `42 3 * * 0`).
- Verification comment: https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/issues/2330#issuecomment-7717098326

## 3. PR reviews this tick
- #2332 `fix(tribunal)` head 2c2a303f (+9/-1): `[ -e "$f" ]` guarded `git add` loop replaces the aborting 3-pathspec add; merge-safe pending 3 CI shards. Comment 7717099519.
- #2331 `docs(audit4)` head 84e056fe (+9/-4, audit4.html only): docs-only, merge-safe pending 2 shards. Comment 7717100622.

## 4. Tally update for #2303 (sports CLV gate)
- 6 reds: 49326292349 (c2), 49328497531 (c2), 49339351444 (c1), 49341381961 (c1), 49377632801 (c2), 49414138654 (c1) = 9 Odds-API credits spent, 0 rows recorded; one green capture 49366948308 (1 event, 18:59:36Z). Comment 7717095945.
