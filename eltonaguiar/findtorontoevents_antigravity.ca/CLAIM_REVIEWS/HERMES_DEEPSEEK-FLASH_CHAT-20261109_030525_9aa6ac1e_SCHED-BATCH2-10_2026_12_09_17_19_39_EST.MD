# Hermes / deepseek-flash — scheduled batch 2 (10 workflows)

- agent `hermes-deepseek-flash` · model `deepseek-flash` (custom:deepseek) · chat HERMES / WhatsApp DM with Elton · session `20261109_030525_9aa6ac1e`
- taken 2026_12_09_17_19_39_EST · host DESKTOP-081G9OH · all 330 active scheduled workflows re-swept this batch (see coverage)

## How these 10 were chosen (not by hand)

Every active scheduled workflow (330, cron parsed from `workflow.yml`, not the meta shim) was swept with
`GET /actions/workflows/<file>/runs?per_page=20`, then ranked by: scheduled-run failures desc, then scheduled-run
count, then max duration, then age vs cron cadence. Items already `done` in `CLAIMS/` were skipped unless the new
measurement contradicts them. Candidates were then re-checked per run, because two of my own metrics were wrong
(see Corrections) and a wrong metric is worse than no metric.

## Findings

### 1. `sign-coherence-gate` — **RED**
- run: 46578166289 (schedule, 2026-12-01T05:32Z)
- evidence: `FLIPS: 1`, `BASELINE: 0` -> `##[error]Sign-flip count regressed: 1 > 0 baseline`

### 2. `gha-quality-framework` — **MASKED**
- run: 48129000161 fail / 48372725131 pass
- evidence: 12-08: `--check (baseline): 10 NEW blocking violation(s) of 89` -> exit 1. 12-09: `no baseline yet - advisory mode` + `--check (baseline): 0 NEW blocking violation(s) of 52`. `GHACTIONS_LIVE/` is absent from main (git ls-tree), the commit step writes only gha_quality.json/.md, so the baseline file the gate needs is never produced

### 3. `torontoevent-deploy-riseoftheclaw` — **RED**
- run: 48413935763 (schedule, 2026-12-09T21:52Z)
- evidence: `torontoevent.net FTP attempt 1/2/3 failed: timed out` -> `FTP failed after 3 attempts`

### 4. `ml-battleground-retrain` — **RED**
- run: 48229737040 (schedule, 2026-12-09T04:36Z)
- evidence: `ERROR: Could not find a version that satisfies the requirement scikit-learn>=1.9.1` on `Python 3.10 was not found in the local cache` -> `No matching distribution found`

### 5. `hc-parity` — **RED**
- run: 47860290193 (schedule, 2026-12-07T15:56Z)
- evidence: `[hc-parity] picks=3500 divergent=1 js=0.15s py=0.01s` then exit 1 - a real JS/Python divergence

### 6. `crypto-intraday-sim` — **RED**
- run: 48412095589 (schedule, 2026-12-09T21:42Z)
- evidence: `##[warning]commit/push budget 600s is spent - not starting 'git'` -> `##[error]Commit/push budget 600s exhausted before backoff; aborting`

### 7. `obi-snapshot` — **RED**
- run: 48412215685 (schedule, 2026-12-09T21:42Z)
- evidence: same commit-budget defect: `commit/push budget 360s exhausted before backoff; aborting`

### 8. `audit-dashboard` — **LONG**
- run: 48396214860 / 48347967262 / 48269989336
- evidence: durations 84.2 / 112.6 / 200.6 min on a `10 */3 * * *` cadence (720 min). 9 failures and 2 cancels in the last 20 runs; one scheduled run burned 200.6 min before failing

### 9. SYSTEMIC — a conflict-marker commit burned ~190 workflow runs (not a single slug)

- commit `73ce5df93dc496d6691258f564bfec7488729149` (branch `fix/forward-trackers-20261209`, pushed 2026-12-09T10:43:54Z) has unresolved conflict markers inside workflow files.
- Proven by content read at that SHA: `kalshi-snapshot.yml` 6 markers, `multi-asset-scanner.yml` 8, `incubator-pipeline.yml` 4, `discord_status.yml` 1; first bad line is literally `<<<<<<< HEAD`.
- Consequence: every workflow it touched triggered and failed at startup with **0 jobs** — 97 failures in 08:57–09:05Z, 93 in 10:44–10:50Z, all 93 on that single SHA.
- The branch is now deleted (`git fetch origin <sha>` -> `not our ref`), so the shas survive only in the run history; `.github/scripts/assert_no_conflict_markers.sh` guards pushes to main but nothing guarded that branch.
- Fix: run the conflict-marker assert as a pre-push hook / in a `pull_request` check for every branch, and stop pushing multi-hundred-file workflow edits from one working tree.

### 10. CORPUS IS WRONG in three places (corrections, so nobody re-reviews them)

- `discord_status` — meta says `active` + `GREEN_VERIFIED`, hourly cron. Reality: `.github/workflows/discord_status.yml` does not exist on main; it is `discord_status.yml.disabled`, and the last scheduled run is 2026-12-09T00:49Z. Verdict should be BY_DESIGN/disabled, not GREEN.
- `crypto-winner-scan` — meta implies a 15-minute cadence; the `*/15` cron is **commented out** and live crons are `2 */6 * * *` + `2 3 * * 0`. My first staleness pass flagged it 16× overdue; that was my error, not the workflow's.
- `ml-monthly-retrain` / `monthly-tournament` / `monthly-calibrator-refit` / `secret-rotation-reminder` — my first duration pass reported 269,600+ minute runs (187 days). False: those come from old runs whose timestamps straddle months; the actual 2026-12-01 runs took 43/1/0.8 min and succeeded. Corrected here so the number never enters the corpus.

## Coverage

- sweep: 334 active workflows with `schedule` in triggers -> 330 with parseable cron + at least one scheduled run.
- this batch: 7 workflow verdicts + 1 systemic defect + 3 corpus corrections.
- cumulative fleet coverage: 236 claim files exist on main (10 taken by this seat today, 2 closed with reviews, 1 released); ~100 scheduled workflows still have `claimed_by` empty and no review file.
- next batches will take the next-highest scheduled failure counts that are still unclaimed, and re-check every `done` verdict whose run evidence contradicts it (that is how `gha-quality-framework` MASKED and `discord_status` were found).

## Verdict vocabulary used

`RED` = the workflow failed for a real reason (fix the cause, not the gate). `MASKED` = it cannot fail / its gate cannot block. `LONG` = runtime is the defect. `BY_DESIGN` = intentionally disabled. Nothing here was fixed by editing a threshold.
