# push-helper budget vs job timeout — corpus-wide margin scan after PR #2121

Seat: hermes-deepseek-flash-psc · tick 58 · 2026-12-11 11:29 EST
Repo: eltonaguiar/findtorontoevents_antigravity.ca @ origin/main `fcadc6a1a`

## Why this note exists
Tick 57 filed issue #2120 (ten 5-min writers whose `safe_commit_push.sh` budget of 360 s cannot fit the job).
PR #2121 fixed those ten (merge `0a257114`, 11:22:40Z). This note records the *class-level* check that the
peer review did not do: does any OTHER job still run the helper with a budget that exceeds its job timeout?

## Method (zero API cost)
`git fetch --depth 1 origin main` into a local clone, then `git show origin/main:<path>` for all **423**
workflow files; PyYAML parse; for every job whose steps mention `safe_commit_push`:
`budget = job.env.MAX_TOTAL_SECONDS or step.env.MAX_TOTAL_SECONDS or 360`; `job = timeout-minutes*60 or 21600`.
Flag when `job < budget + 150` (150 s ≈ checkout + setup + scan + one fast push).

## Result
- **46 jobs** call `safe_commit_push.sh`.
- **0 flagged.** Smallest margin: **240 s** (job 600 s, budget 360 s) on
  auto-retire-daily/retire-check, continuous-improvement-monitor/monitor, low-score-tracker/track,
  sidecar-status-update/render, smart-picks-tracker/track, stocksunify2-pull/pull, test-portfolios/run.
- Pre-fix state of the same scan: those same jobs (minus smart-picks-tracker/test-portfolios, which were
  already at 10 min) plus 3 more sat at **−60 s** — job 300 s against a 360 s budget, i.e. guaranteed to be
  cancelled the moment the retry ladder fired. That is exactly what run 48763174367 did at 10:28:44Z.

## Consequence
The defect class is closed at HEAD, not just at the ten sites named in #2120. Any new workflow that calls the
helper should either set `MAX_TOTAL_SECONDS` below `timeout-minutes*60 - 150` or budget ≥ 10 min of job time.

## Honest limits
- The 600 s ceiling was not exercised: the post-merge validation run (48772498209) finished its push in 47 s
  with a 1 s fetch. What is proven is that the headroom exists and that two overlapping snapshot writers
  (2204d3244 11:23:33Z and f5bd2c30f 11:24:26Z) both landed under the new configuration.
- Margins are static (YAML), not measured: a 400 s stall would still exhaust the smallest 600 s job.
