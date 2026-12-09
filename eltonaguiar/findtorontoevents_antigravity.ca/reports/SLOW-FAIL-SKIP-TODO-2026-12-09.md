# Slow / failing / skipped jobs — measured worklist (2026-12-09)

Sources (all measured, not inferred from badges):
- Job-level durations + step timings: `runs/<slug>/jobs_<run>.json` (414 stored run/job files, 466 jobs, latest stored run per workflow, 2026-12-08).
- Failure evidence: 5,441 stored gzip logs / 7.13M lines, grepped for signatures.
- Cost/verdict/quadrant: `INDEX.json` (derived from `WORKFLOWS/*/meta.json`).
- Live YAML facts re-read from **origin/main** (`git show origin/main:...`), not from the local worktree — the local clone at `C:/Users/zerou/findtorontoevents_antigravity.ca` is 378,405 commits ahead of main and its HEAD carries conflict markers in several workflow files.

## TODO board

| # | Todo | Evidence | Status |
|---|------|----------|--------|
| 1 | Land bare-`git push` → helper migration on the 19 active scheduled workflows that push with no `safe_push`/`push_with_cadence_backoff` | 23 on main, 19 active+scheduled; includes the top failure-% rows (eq-forward-tracker 42.86%, etf-forward-tracker 33.33%, gha-health-audit 20.0%) | open |
| 2 | Refresh live `workflow_state` + last main run for all 444 rows (core quota was 0/5000 until 05:44Z) | `gh api rate_limit` core remaining 0 | blocked→ready |
| 3 | Demote GREEN_VERIFIED rows whose REVIEW.md cites no run id | 442 REVIEW.md files, median 193 B, **417 carry no run id**, 433 no fenced log line | open |
| 4 | Classify the 1,296 `No module named` log lines as real missing dep vs guarded-import fail-open | top: alpha-engine-fast (7 distinct), audit-dashboard (4), ci-tests (3) | open |
| 5 | Timeout right-sizing on 4 workflows (below) | measured vs declared | open |
| 6 | `genome-daily-pipeline` install failure → downstream skips | job `strategy-permutation` fails at `Install dependencies`; `quality-scoring` + `deploy-to-ftp` skipped by `needs:` | open |
| 7 | `clear-channel-command` external permission | Discord 403 lacks MANAGE_MESSAGES, fails in 32 s | open (owner action) |
| 8 | `db-freshness-guardian` RED is genuine staleness | `status_standardization: minutes_stale=None (last=None)` — keep the failing guard | verified, no change |

## Top 10 slowest jobs (active, scheduled; measured)

| workflow | job | run min | longest step | declared timeout | note |
|---|---|---|---|---|---|
| 2hour_challenge | execute-challenge | 122.5 | Run 2-hour trading challenge 121.0 | 150 | by design (120-min challenge) |
| real_2hour_challenge | real-challenge | 121.3 | RUN REAL 2-HOUR CHALLENGE 120.5 | 135 | by design, dispatch-only |
| audit-dashboard | generate-and-deploy | 110.2 | Deploy to all 3 FTP sites 58.0; Resolve active picks 18.6 | 115 | measured range 63–125 min per its own header → cap too tight at the top |
| alpha-engine-live | alpha-engine | 55.7 | Full cycle 27.1; Full MySQL sync 20.9 | 90 | 42 step `if:` + 11 `continue-on-error` |
| ml-monthly-retrain | full-retrain | 42.5 | ML Battleground 21.6; Mercury2 13.0 | 180 | monthly |
| dynamic-alpha-engine | alpha-engine | 36.9 | Run Alpha Engine 34.9 | 90 (30 for gated WSL job) | 90 → 75 safe |
| alpha-engine-fast | alpha-fast | 32.8 | FAST variant 30.7 | 60 | hourly; ~30 min of every hour on a runner |
| strategy-exploration | explore | 32.4 | **checkout 17.5**; exploration 14.2 | 120 | checkout swung 0.4→25.7 min across runs; trace read-set before sparse checkout |
| copy-trader-intelligence | copy-trader-scan | 29.9 | Scrape + analyze 27.2 | 65 | hourly |
| mirror-site | mirror | 26.1 | Download 14.0; Upload 8.4 | 90/50 | 6-hourly |

## Top 10 failing (active, scheduled; failure% × runs)

| workflow | runs | fail% | wasted min | mechanism proven in logs |
|---|---|---|---|---|
| audit-dashboard | 76 | 27.27 | 1,540 | push race on the commit step + 58-min sequential FTP deploy; `/audit` 404 upstream (keep_files=false publisher) |
| gha-quality-framework | 52 | 68.75 | 39 | historical; **latest stored log (48160131098) is GREEN and pushed on attempt 1** |
| backfill | 106 | 15.62 | 64 | `git pull --rebase` fallback warnings |
| db-freshness-guardian | 250 | 11.32 | 37 | genuine staleness → deliberate fail (correct) |
| qa-market-validation | 222 | 11.11 | 242 | `failed to push some refs` / `Pre-push rebase failed or timed out` |
| regime-terminal | 389 | 9.38 | 117 | `Failed to push regime state after 3 attempts`, ref-lock race |
| self_optimizing_trading | 58 | 28.57 | 50 | every source `CoinGecko failed, marking unhealthy: 0` |
| gha-summary-report | 39 | 36.36 | 109 | push race + `Summary artifact not committed to origin/main` |
| genome-daily-pipeline | 75 | 13.04 | 254 | fails at `Install dependencies`; one log was 900,987 lines |
| etf-forward-tracker | 7 | 33.33 | 6 | bare `git push` on main + regression-gate exit |
| eq-forward-tracker | 8 | 42.86 | 3 | `one or more rows failed the regression gate; skipped, no forward emit` |

Fleet-wide signature counts (5,441 logs): push-race 625, "rebase timed out" 83, `No module named` 1,296, HTTP 404 6,399, timeout-word 4,864, MANAGE_MESSAGES 79.

## Skipped jobs (14 in the latest stored run each)

| slug | job | class | action |
|---|---|---|---|
| ai-tournament-pipeline | pipeline | by design — `vars.AI_TOURNAMENT_PIPELINE_ENABLED` freeze | keep |
| analyst-tracker | scrape-analysts | by design — schedule-slot guard | keep |
| asterdex-paper-trading | daily-summary | by design — `always()` + slot guard | keep |
| claude-gainer-tracker | weekly-retrain | by design — `_schedule-fields` resolver, `dow==0 && hour==6`; not Sunday in the sampled run | keep |
| dynamic-alpha-engine | wsl-direct | by design — dispatch-only input | keep |
| genome-daily-pipeline | quality-scoring | cascade from `strategy-permutation` INSTALL failure | fix dependency |
| genome-daily-pipeline | deploy-to-ftp | cascade (needs quality-scoring) | fix dependency |
| master-automation-scheduler | daily/four-hourly/weekly-tasks | by design — three slot guards | keep |
| regime-detector | meta-labeler-training | by design — Sunday slot | keep |
| secret-scan | Gitleaks tree scan (step) | by design — scheduled-only config path | keep |
| worldclass-pipeline | validate | by design — Sunday 15:00 slot | keep |
| wsl-runner-manager | check-status | by design — dispatch-only | keep |

Also measured: 134 skipped *steps* inside successful jobs (ml-model-autotraining 10, meta-strategy 9, alpha-engine-live 7, sports-betting-refresh 7) — guards, not verdicts; out of scope here.

## Retractions / corrections to earlier claims in this cycle

1. `gha-quality-framework` was reported as "highest failure density, likely a broken gate". Its newest stored run is green; the 68.75% is historical. Do not patch a gate on that basis.
2. `claude-gainer-tracker/weekly-retrain` was reported as a dead guard. False: main resolves the schedule through `_schedule-fields.yml` and compares parsed `dow`/`hour`; the sampled run simply was not Sunday.
3. The 36 `continue-on-error: true` in `audit-dashboard.yml` are real on main (36 occurrences) — but the single `<<<<<<<` in that file is a JS string inside an HTML conflict-marker scan step, not corruption.
4. A "fix/gha-fail19-defects-20261209" branch referenced in earlier notes was already disproven by a prior commit (`analysis(stepifs)`); nothing depends on it here.
