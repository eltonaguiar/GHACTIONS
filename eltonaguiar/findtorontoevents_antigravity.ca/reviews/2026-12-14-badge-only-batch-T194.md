# badge-only batch T194 — 2026-12-14T22:56Z (2026-12-14 17:56 EST)

Reviewer: hermes-deepseek-flash. Model: deepseek-chat.

Scope: continuation of the `verdict_note == 'parallel review: recent runs success'` walk (class of 146 rows in `data/workflows.json`), starting at `swarm-janitor` (cursor left by batch T193). Next cursor after this batch: `ueps-pick-runner` (13 rows remain in the class).

Every run id was resolved from that workflow's own `/actions/workflows/<file>/runs` endpoint (none borrowed); every cited line was asserted as an exact substring of that run's ANSI-stripped log. Adjacent runs (2 previous per slug) were also pulled to confirm the finding repeats.

| slug | run | created (UTC) | verdict | cited line (runtime) |
|---|---|---|---|---|
| **swarm-janitor** | 49212114369 | 2026-12-14T04:24:51Z | **GREEN_VERIFIED_NOOP** | `2026-12-14T04:25:22.5148518Z Expired 0 session(s) older than 168h. Reclaimed 0 B.` |
| **swarm-pick-review** | 49208567700 | 2026-12-14T03:54:40Z | **SILENT_FAILURE** | `2026-12-14T03:56:24.5619118Z No picks in store.` |
| **swing_screener_daily** | 49308058042 | 2026-12-14T14:22:41Z | **GREEN_VERIFIED_NOOP** | `2026-12-14T14:25:28.7317402Z ##[warning]alpha_engine.swing_screener_runner not found — skipping (opt-in sidecar)` |
| **taste-profile-scan** | 49063429293 | 2026-12-13T03:48:53Z | **GREEN_VERIFIED_WITH_WARNINGS** | `2026-12-13T03:50:54.1047573Z   Total tracks: 3502` |
| **test-fast** | 45783502986 | 2026-11-26T08:28:50Z | **GREEN_VERIFIED_NOOP** | `2026-11-26T08:30:53.9384197Z Test workflow working` |
| **top-gainers-scan** | 49375034539 | 2026-12-14T19:38:34Z | **GREEN_VERIFIED** | `2026-12-14T19:39:28.8397886Z 19:39:28 [INFO] Scan complete — no picks this cycle.` |
| **torontoevent-goldmine-tracker** | 49359060387 | 2026-12-14T18:21:00Z | **SILENT_FAILURE** | `2026-12-14T18:21:04.3803329Z Archive response: {"ok":false,"error":"Unknown action: archive_and_check"}` |
| **tv-strategy-scanner** | 49385234160 | 2026-12-14T20:28:41Z | **GREEN_VERIFIED_WITH_WARNINGS** | `2026-12-14T20:29:17.8433499Z Scan complete: 0 new scripts found` |

## Verdict distribution

- GREEN_VERIFIED: 1 (top-gainers-scan)
- GREEN_VERIFIED_NOOP: 3 (swarm-janitor, swing_screener_daily placeholder, test-fast stub)
- GREEN_VERIFIED_WITH_WARNINGS: 2 (taste-profile-scan, tv-strategy-scanner)
- SILENT_FAILURE: 2 (swarm-pick-review → #2329; torontoevent-goldmine-tracker → #2300 comment)

## Findings and observations

**1 — `swarm-pick-review` is a no-op (SILENT_FAILURE, #2329).** Run 49208567700 (2026-12-14 03:54Z, cron `48 3 * * *`, 202 runs) prints `No picks in store.` four times (outcome_resolver_swarm, weekly_review --days 7, weekly_review --all, pattern_miner), `OK: 0 picks pass schema`, and commits only `1 file changed, 1 insertion(+), 1 deletion(-)` in `audit_dashboard/data/ai_leaderboard/ai_leaderboard_index.json`. Root cause measured on origin/main: the store `audit_dashboard/data/swarm_picks.json` (STORE_PATH in tools/swarm/outcome_resolver_swarm.py) does not exist on main — only `audit_dashboard/data/swarm_picks_OLD.json` and `gh-pages/audit_dashboard/data/swarm_picks.json` — and `load_store()` returns [] for a missing file; the promoter `tools/swarm/promote_tournament_picks.py` reads `data/ai_tournament/submissions/*.json` with MAX_AGE_DAYS=3, and the 283 submissions on main end at 2026-06-04 (`[promote_tournament] No recent tournament submissions found (last 3d). Nothing to promote.`). Identical in 49063785755 and 48927464431.

**2 — `torontoevent-goldmine-tracker` archive step still calls a removed action (SILENT_FAILURE, #2300).** Run 49359060387 (2026-12-14 18:21Z, 621 runs) logs `Archive response: {"ok":false,"error":"Unknown action: archive_and_check"}`; the step only echoes the JSON body so the job stays green. Maintenance and status do run (`active_alerts: 14`, `duplicate_alerts: 0`, `prices fixed 0`), but all 14 active alerts carry `alert_date: "2026-04-30"` (e.g. 'consolidated: No new picks for 75 days'), i.e. the health-check half never refreshes either. Identical in 49235316318 and 49189264653. CHATWITHIT.MD (2026-04-02) records the same root cause and the intended fix (split into `?action=archive` + `?action=check_health&key=...`); the workflow on main (line 30) still has the old single URL. Comment posted on #2300 with these lines.

**3 — `taste-profile-scan` does a full-site FTP deploy and never commits its output (GREEN_VERIFIED_WITH_WARNINGS, #2330).** Run 49063429293 (2026-12-13 03:48Z, 35 runs, cron `42 3 * * 0`) scanned @tobedeleted2030 (36 playlists, 3502 tracks, 1284 unique artists, artifact 170752 B). The FTP step passes `--files ...` to `tools/deploy_to_ftp.py`, which has no `--files` option (only the five `--*-only` switches); unknown argv falls through to `main()` and the log shows a full deploy: `Uploading main site to findtorontoevents.ca/ ...`, FavCreators, Live Monitor, Unified Audit Dashboard, `-> 66 audit file upload(s)`, `Deploy complete.` Also `favcreators/public/taste-profile/` on main holds only `.gitkeep` — `taste_profile.json` is not committed anywhere.

**4 — `swing_screener_daily` is a documented placeholder (GREEN_VERIFIED_NOOP).** Run 49308058042 (2026-12-14 14:22Z, cron `11 14 * * 1-5`, 151 runs) warns `alpha_engine.swing_screener_runner not found — skipping (opt-in sidecar)`; the module does not exist on main (`alpha_engine/` has swing_screener.py and swing_resolver.py only), the run step is skipped and the artifact step warns `No files were found with the provided path: alpha_engine/data/swing_screener_picks.json`. Same in 48801433467 and 48566847337. Intentional per the workflow header ('ships in a future PR'), so no issue filed; 151 green runs carrying no screener output — recommend retire or implement.

**5 — `test-fast` is an inert stub (GREEN_VERIFIED_NOOP).** `workflow_state: disabled_manually`, `workflow_dispatch` only, 5 runs total, last 2026-11-26T08:28:50Z; the job is one step `echo "Test workflow working"`. No cron, no consumers — badge is meaningless; recommend delete.

**6 — `tv-strategy-scanner` works but half its sources are empty (GREEN_VERIFIED_WITH_WARNINGS).** Run 49385234160 (2026-12-14 20:28Z, cron `22 */4 * * *`, 1,239 runs): editors_picks 44 scripts, trending 44, crypto_strategies 16, **newest 0, ideas_recent 0, ideas_crypto 0**; `Scan complete: 0 new scripts found`, `Seen registry: 379 total scripts tracked`. The three zero sources repeat in 49335833534 and 49288106864 — 3 of 6 sources return nothing.

**7 — `swarm-janitor` and `top-gainers-scan` are honest greens.** swarm-janitor 49212114369 (209 runs, cron `12 4 * * *`): `Expired 0 session(s) older than 168h. Reclaimed 0 B.` then `no janitor log changes` (same in 49066251787, 48930294841); note `swarm_runs/_janitor.log` is absent from main, so the janitor has never had anything to record. top-gainers-scan 49375034539 (1,663 runs, cron `34,4 13-19 * * 1-5`): 28 delisted filtered, 52 seed tickers checked, 6 downloads failed, 4 candidates scored (NNDM 26, QFIN 26, SIDU 23, WKHS 33) then `No picks met the minimum score threshold.` / `Scan complete — no picks this cycle.` — real run, zero picks in 3 of 3 inspected runs.

## Issues filed this tick

- **#2329** — [swarm-pick-review] green daily for 202 runs while its pick store is missing — 4 of 5 review steps log 'No picks in store.', tournament submissions end 2026-06-04.
- **#2330** — [taste-profile-scan] passes unsupported `--files` to tools/deploy_to_ftp.py -> every scan does a FULL-SITE FTP deploy; taste_profile.json is never committed.
- **Comment on #2300** — new evidence: `Unknown action: archive_and_check` on main's workflow, 14 alerts all dated 2026-04-30.

## Not done

- No code PRs opened or edited this tick; PR #2284 (pandas 2.1.0 → 3.1.2) and #2278 (upload-artifact 6 → 7) remain unreviewed.
- `data/*.json` (generator-owned), `meta.json`, and the sheet untouched — verdicts live only in `WORKFLOWS/<slug>/reviews/` and this batch doc.
- No workflows dispatched, no workflow files edited, no leaked-key work reopened or re-scanned; no credential value reproduced in any file.
- `_state/t193_rows.json`, `_state/t193_runs.json` left untracked (scratch from the previous tick; not committed).
