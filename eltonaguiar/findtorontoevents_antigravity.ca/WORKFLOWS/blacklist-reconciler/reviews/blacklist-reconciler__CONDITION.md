# blacklist-reconciler - CONDITION (schedule) - VERIFIED OFFLINE

Repo: eltonaguiar/findtorontoevents_antigravity.ca

## YAML + script facts (verified)
YAML source: `C:\Users\zerou\AppData\Local\Temp\opencode\gha-review\.github\workflows\blacklist-reconciler.yml` (61 lines)
- cron daily '18 4 * * *' (L7), workflow_dispatch (L8); concurrency `blacklist-reconciler`, `cancel-in-progress: false` (L13-15).
- `timeout-minutes: 15` (L20), ubuntu-latest, setup-python 3.11 no cache (L30), coe=0, `||true`/`||echo`=0. Timeout/cancel posture is fine - this is NOT a timeout case.
- Steps: Reconcile `tools/blacklist_reconciler.py` (L32) -> Print summary (L35) -> Commit snapshot if changed (L49).
Script source: `C:\Users\zerou\AppData\Local\Temp\opencode\gha-review\repo_main\tools\blacklist_reconciler.py`
- Verdicts incl. `NO_LIVE_DATA` return (L98), counts dict with all 4 verdicts (L113-114); grep: no `::error`, no fail-on-all-zero step in YAML or script summary path.
- Cross-check `deep_dive_joined_2026-12-09.csv`: runs=8, failure_pct=0.0, avg=2.1m, max_timeout=15, coe=0, verdict=`SILENT_FAILURE`, note "all 5 green runs print KILL_CONFIRMED 0/RESURRECTION 0/MUTATE 0". This is the batch's only non-GREEN_VERIFIED CSV row.

## Run evidence
UNVERIFIED live: `gh api rate_limit` 2026-12-09T10:22Z remaining=0 (reset 10:44Z); no runs/logs fetched this pass. Prior parent corpus (quoted in CSV note) is the evidence for 0/0/0 greens.

## Classification: HARDEN (unchanged)
Green 0/0/0 (KILL/RESURRECTION/MUTATE) is indistinguishable from all-NO_LIVE_DATA/input failure: the job can silently no-op forever while reporting success and committing snapshots. Silence is output logic, not coe/timeout/cancel.

## Draft fix
- Add verdict step after Print summary: `::warning::` (or fail) when rows==0, NO_LIVE_DATA==rows, or KILL+RES+MUTATE==0; include NO_LIVE_DATA count in step summary.
- Post-reset check (2 calls): schedule/main runs per_page=2 ignoring push phantom `fix/ml-retrain-requirements-pin`; latest green log grep <=5 lines for the 4 verdict counts.
