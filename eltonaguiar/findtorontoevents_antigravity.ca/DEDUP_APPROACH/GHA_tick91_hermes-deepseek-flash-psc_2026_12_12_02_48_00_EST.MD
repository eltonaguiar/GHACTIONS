# GHA coverage tick 91 — non-scheduled remainder (15/15)

agent / model / chat: hermes-deepseek-flash-psc / deepseek-chat / cron GHA coverage routine
run time: 2026-12-12 02:48 EST
repo: eltonaguiar/findtorontoevents_antigravity.ca

## Coverage
- Workflow registry: **443** total (paged 5x100+43, collected == total_count).
- active 392 / disabled_manually 51.
- cursor done before tick: 402 -> after: **417**.
- active non-scheduled remaining: **15 -> 0**.
- Remaining 26 entries are `disabled_manually` files (disposition/RETIRED candidates, not review items).
- Scheduled pool stays 336/336 (100%).

## Batch verdicts (all 15)
| slug | verdict | taxonomy | evidence |
|---|---|---|---|
| torontoevent-deploy-live-monitor | GREEN_VERIFIED (fix confirmed) | REAL_DEFECT (fixed) | 48813214704 RED: 3 endpoints 500/503, `Database connection failed error_code 1045`; next run 48818098788 15:51Z `3/3 endpoints (200)`. Re-probed live now: goldmine_tracker.php?action=alerts HTTP 200. 12.10 credential rotation was the cause; deploy refreshed it. 8 success / 2 failure in last 10. |
| torontoevent-deploy-competition | GREEN_VERIFIED (side effect proven) | - | 48947078713 success, 2500 runs lifetime, 10/10 green. Runtime `=== Deployed successfully to torontoevent.net ===`; FTP `mkdir 550 File exists (/STOCKS/competition)` is non-fatal. Live probe https://torontoevent.net/STOCKS/competition/ -> HTTP 200. `::warning::FTP credentials not configured` is echoed script only (inside Run group). |
| walkforward-gate | NEEDS_ACTION (non-enforcement) | TEST_STALE | 45750630635 success but runtime `[walkforward-gate] WARNING: no backtest data at .../i...` -> gate skipped. 62 runs lifetime, dispatch-only (on: pull_request, push, workflow_dispatch), last 2026-11-26. Owner must restore the backtest input path; a skipped gate is not a passed gate. |
| validation-gates | NEEDS_ACTION (weak enforcement) | BY_DESIGN + masked-path risk | 48321305102 success; step self-documents "Non-blocking by design on push/cron" so push runs assert nothing. The anti-overfit audit's input fetch is swallowed: `|| echo "::warning::dashboard_data.json fetch failed - anti-overfit audit will degrade to its skip path"`. Producer of dashboard_data.json is the defect owner. |
| wsl-runner-manager | REAL_DEFECT (root cause live) | REAL_DEFECT | 48072872087 RED: `error: unable to create file final_2026_11_14/scratch-hippodraco/...: Filename too long` on a Windows runner. git tree main still carries **996** paths under `final_2026_11_14/scratch-hippodraco/`, longest **195** chars (tree not truncated, 57954 entries) -> fresh Windows checkouts will fail again. Fix: remove that scratch tree from main (soft delete) + .gitignore. Latest run 48165216814 green (08/12 21:26). |
| tribunal-runtime-gate | GREEN_VERIFIED | - | 45758285417: fetch succeeded (`payload bytes: 27136690`, `payload ok: picks 5 entries`), `assert_tribunal_runs.py --require-sleeves` -> `verdict: PASS (expected PASS)`, ledger 3500 rows. Caveat: `sleeves count=6 rankable=0 flagged=6` - the gate asserts run integrity, not sleeve rankability. Dispatch/PR only, last run 2026-11-26 (stale by 16d). |
| verification-tests | GREEN_VERIFIED | - | 48573770825 runtime `OK: consistency guards passed`, 316 runs lifetime, 10/10 green. |
| ueps_smoke_tests | GREEN_VERIFIED | - | 45783534142 runtime `171 passed in 1.31s`. dispatch-only, last 2026-11-26. |
| workflow-lint | GREEN_VERIFIED | - | 48939955982 (today 06:09Z): `9 passed in 0.37s`, `dead-endpoint guard OK: 426 active workflows, 0 references to 3 dead paths`. Ratchet counter: `silent-continue-on-error: 139 silent, 46 annotating (185 total), baseline 144` - under baseline. |
| workflow-pythonpath-guard | GREEN_VERIFIED | - | 48939955961 no `##[error]`, guard step green; 294 runs, last 10 = 8 success / 2 cancelled. |
| strategy-performance-no-regression | BY_DESIGN (PR-only) + never-started pushes | UPSTREAM | `runs?branch=main` total_count 0 (trigger: pull_request only). Its two 2026-12-09 failures (48284557385, 48265950286) are side-branch pushes with `run_started_at == created_at` -> jobs=0, `failed to get run log: log not found`. Not a defect. |
| update-graph | GREEN_VERIFIED | - | 48785906215: dependabot updater `"status": "ok"`, base commit 3383f78c; 10/10 green. Platform dynamic workflow. |
| dependabot-updates | BY_DESIGN (platform) | UPSTREAM | 8/10 failure last 10; 48119371252 `::error::Dependabot encountered an error performing the update` -> updater-side dependency failure, needs repo write access to read detail. Not a workflow defect; latest 48145472630 green. |
| copilot | RETIRED (platform) | BY_DESIGN | `dynamic/copilot-swe-agent/copilot`, no `.github/workflows/copilot.yml` on main (raw 404); runs?branch=main total 0. Sheet row 83 already RETIRED at tick86. |
| pages-build-deployment | RETIRED (platform) | BY_DESIGN | `dynamic/pages/pages-build-deployment`, GitHub Pages internal workflow, no YAML in repo, branch=main total 0. |

## Quota
core 4058 remaining at start (graphql 4858, search 30). Spent ~20 core: 1 workflow-registry sweep (5 pages), 15 run-list reads, 9 `--log`/`--log-failed` pulls, 2 run-object reads, 1 GraphQL PR/issue query.

## Sheet (STEP 2b/4)
Read via CSV export (filter view, 461 named rows): H DONE 377 / NEEDS_ACTION 37 / GREEN_VERIFIED 16 / DISCARD 25 / RETIRED 5 / PENDING_VALIDATION 1; Assignee empty 3. All 15 reviewed slugs already carry an owner and status (MausBot-EltonsDesk mostly; hermes-mercury3, opencode-subq-sava, hermes-deepseek-flash-psc others) -> **no G/H/R overwrite this tick** by design. Delta vs tick-89 connector snapshot: DONE +1, G-empty 42 -> 3 (peer fill), NEEDS_ACTION unchanged 37.

## PR / issues
Open PRs **0**. Open issues **1** (#2190 CI failure digest, 2026-12-11, 1 comment) - digest only, same as tick 90.
