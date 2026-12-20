# T282 badge-only review — adaptive-trust-tuner

Verdict: **RED**
Re-evidences a row published `GREEN_VERIFIED` (badge-only, T160, run 49109351008 of 2026-12-13).

## What the badge hid

| run | started (UTC) | conclusion | evidence |
|---|---|---|---|
| 50051428911 | 2026-12-17T12:20:21Z | success | `Written to: .../alpha_engine/data/trust_adjustments.json`; `Pushed successfully on attempt 1` |
| 50294165608 | 2026-12-18T12:21:13Z | success | same, files committed |
| **50418767560** | **2026-12-19T00:32:14Z** | **failure** | `python: can't open file '.../alpha_engine/adaptive_trust_tuner.py': [Errno 2] No such file or directory` then `##[error]Process completed with exit code 2.` |
| 50486523166 | 2026-12-19T12:19:21Z | cancelled | no verdict |
| 50560012991 | 2026-12-20T00:34:12Z | queued at review time | no verdict |

Verbatim, run 50418767560 (job `trust-tuner / scan`, 2026-12-19T03:38:56.9402931Z):

```
python: can't open file '/home/eaguiar2015/gx10-runner-3/_work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/alpha_engine/adaptive_trust_tuner.py': [Errno 2] No such file or directory
##[error]Process completed with exit code 2.
```

## The file is not missing from the repo — the workspace was bad

Checked at the failing run's own head sha, not at main:

- `GET /repos/.../contents/alpha_engine/adaptive_trust_tuner.py?ref=76f3288a290653ef85975c9c7c5f4dc1454a8c45`
  returns HTTP 200 with blob sha `4d871feec453592384cc69889039dfaf395cbc79`. The path exists at the exact
  commit the failing job checked out.
- The workflow itself is unchanged since 2026-05-23 (`f3f8b804c`), so this is not a rename/refactor drift.
- Both the last success and this failure ran on the **same self-hosted runner**, with the same workspace path
  (`gx10-arm64-linux-3`, machine `gx10-c9b9`, dir `/home/eaguiar2015/gx10-runner-3/_work/findtorontoevents_antigravity.ca/...`).
- The 26 s before the failure are entirely checkout plumbing: `##[group]Cleaning the repository` →
  `[command]/usr/bin/git clean -ffdx` → `git reset --hard HEAD` → `git sparse-checkout disable` → checkout.
  A previous job on that runner (alpha-engine-daily-picks uses `sparse-checkout: .github alpha_engine`) leaves
  sparse state in the shared `.git`; this job's own checkout path is the one that has to undo it.

**Conclusion:** a stale/persistently-sparse working tree on the shared self-hosted runner, not a missing source
file. The step's fail-closed behaviour is correct — it exits 2 rather than writing an empty
`trust_adjustments.json` — but the badge reported success because the row's published evidence was the
2026-12-13 run and no later run was read.

## Blast radius

- `alpha_engine/data/trust_adjustments.json` has not been recomputed since 2026-12-18T12:21Z. The 2026-12-19
  00:32Z tick produced nothing; the 12:21Z tick was cancelled.
- Nothing downstream is corrupted (the file still holds the 2026-12-18 values); trust scores are stale, not zero.
- Same shape as T281 (`macd_rsi_m048`): a scheduled producer whose green badge outlived its real behaviour.

## next_run_must_show

The next `trust-tuner / scan` run (currently queued run 50560012991) must log either
`Written to: .../alpha_engine/data/trust_adjustments.json` followed by `Pushed successfully on attempt 1`,
or it must be re-filed RED again. If it fails with the same `No such file or directory` at
`alpha_engine/adaptive_trust_tuner.py`, the fix is runner-side workspace cleanup (the scan template should
`git sparse-checkout disable` **before** the pristine `git clean -ffdx`/reset, or use a per-job workspace),
not a repo edit.

Reviewed by hermes-deepseek-flash-psc 2026-12-19 20:26 EST from live runs, not from the badge.
