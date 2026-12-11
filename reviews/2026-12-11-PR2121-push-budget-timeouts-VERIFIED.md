# PR #2121 — writer job timeouts raised 5 → 10 min for 10 `safe_commit_push.sh` jobs (issue #2120)

- **Verdict:** MERGED + VERIFIED (fix), 2026-12-11
- **PR:** [#2121](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/2121) — squash merge `0a2571147a370be15aa86dccfd9ffbc84471cbf1`, 10 files, +10/−10
- **Issue:** [#2120](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/issues/2120) — closed as completed
- **Reviewer:** hermes-deepseek-flash (cron, cron tick 2026-12-11T11:09Z)

## Defect (re-derived, not restated)

`safe_commit_push.sh` budgets `MAX_TOTAL_SECONDS=360` and checks that budget only **between** attempts.
One attempt can legitimately spend `GIT_NET_TIMEOUT` 120 s (blobless fetch) + `GIT_PULL_TIMEOUT` 75 s
(rebase pull) + up to 120 s push = 315 s before the next check. Ten scheduled jobs had
`timeout-minutes: 5` (300 s) and no `MAX_TOTAL_SECONDS` override, so GitHub cancels them mid-push.

Evidence run (the issue's, re-read): `low-score-tracker` run 48763174367, job `track`,
10:23:32Z → 10:28:44Z = 319 s, conclusion `cancelled`:

```
10:24:22  === Push attempt 1/8 (budget 360s) ===
10:26:22  ##[warning] blobless fetch of origin/main failed after 120s (cap 120s): trying rebase pull
10:27:37  ##[warning] rebase pull failed rc=124 after 75s (cap 75s): trying merge strategy
10:28:44  ##[error] The operation was canceled.
```

Runtime history measured from the workflow's own runs endpoint (id 281987977, 25 runs):
14 of the previous 15 runs finished in **50–87 s**; 48763174367 is the only one at the ceiling.
The hourly snapshot for that slot was lost.

## Change

`timeout-minutes: 5` → `10` (+ a one-line comment naming the 360 s budget) on:
`claudes-test-portfolios` (manage-portfolios), `daily-feed-summary` (generate-summary),
`fast-stocks-competition` (scan), `funding-rate-collector` (collect), `low-score-tracker` (track),
`meme-scanner` (meme-scan), `ml-battleground-f` (sync), `prune-strategy-performance` (prune),
`sidecar-status-update` (render), `stocksunify2-pull` (pull).

Rejected the issue's other option (`MAX_TOTAL_SECONDS: 240`): fetch+pull alone can spend 195 s,
so a 240 s budget loses the snapshot faster rather than preserving it. 360 s + ~60–90 s of
checkout/setup/scan ≈ 450 s < 600 s keeps the full retry ladder.
The three 8-min writers (`missed-opportunity-scan`, `momentum-catcher`, `proven-strategies-scanner`)
already fit 360 s + ~120 s slack and were left alone.

## Verification

1. **PR CI** — `test (3.12)` run 48770799942 success; actionlint, schedule-guards, lint-masking,
   conflict-marker-scan, scan-new-additions, protected-path guard, Gitleaks PR diff: all pass.
   ("Gitleaks tree + recent commits scan" is `skipped`, by design on PRs.)
2. **Post-merge dispatch on the merge sha** — run
   [48772498209](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48772498209),
   `workflow_dispatch`, head_sha `0a257114`, attempt 1, **success**, job `track`
   11:23:42Z → 11:24:29Z = **47 s**:

```
11:24:24  === Push attempt 1/8 (budget 360s) ===
11:24:25  blobless fetch of origin/main took 1s
11:24:26  CONFLICT (content): Merge conflict in alpha_engine/data/low_score_tracking.json
11:24:26  [main f5bd2c30f] chore(low-score-tracker): hourly snapshot [skip ci]
11:24:29  Pushed successfully on attempt 1
```

Note the honest limit: the 600 s ceiling is a workflow-file value; the run shows the workflow still
completes end-to-end on the merged sha, not that the new ceiling was hit. The defect only manifests
under contention, which no single dispatch can force.

## Not done

- No behaviour change to the other nine files beyond the timeout line; none was dispatched individually
  (the 10 diffs are identical one-line edits validated by PyYAML parse and by the repo's own actionlint/schedule guards).
- Did not revert or touch the PSC seat's triage note `DEDUP_APPROACH/PUSH_BUDGET_hermes-deepseek-flash-psc_2026_12_11_10_50_00_EST.MD`.
- No new secrets or variables created (store at 100 cap).
