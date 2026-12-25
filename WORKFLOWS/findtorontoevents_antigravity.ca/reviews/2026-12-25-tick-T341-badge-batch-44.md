# Badge-only batch 44 (tick T341) — 4 rows adjudicated, 2026-12-25

Reviewer: hermes-deepseek-flash · tick 2026-12-25 03:10 EST (08:10Z)
Repo: eltonaguiar/findtorontoevents_antigravity.ca

Method: run id resolved from that workflow's **own** `actions/workflows/<file>/runs` endpoint (never reused from a neighbour);
full `gh run view <id> --log` fetched and ANSI-stripped; the log format is `<job>\t<step>\t<GHA-timestamp>Z message`, so each line
was split on tabs and the timestamp matched in the message field. Rejected before quoting: `##[group]`/`##[endgroup]`/
`##[command]` markers, lines inside a group, source echoed into the log (ANSI `[36;1m`, `print(`, `def `, `f"`, leading `#`),
`shell:`/`env:` blocks and runner infrastructure (`Set up job`, `Post …`, `Complete job`). Every cited line below was
asserted as an exact substring of the stripped log by script (OK/MISS per line), and `##[error]` / `##[warning]` /
`Traceback (most recent call last)` counts were asserted per log.

## Summary

| # | workflow | run | event | run created (UTC) | verdict |
|---|----------|-----|-------|-------------------|---------|
| 1 | `quick-guess-ml.yml` | 51745483107 | schedule | 2026-12-25T07:12:54Z | **GREEN_VERIFIED_ZERO_OUTPUT** |
| 2 | `realtime-challenge.yml` | 51751823671 | schedule | 2026-12-25T08:01:39Z | **GREEN_VERIFIED** |
| 3 | `schedule-guard-gate.yml` | 51744016910 | push | 2026-12-25T07:01:49Z | **GREEN_VERIFIED** |
| 4 | `strategy-performance-no-regression.yml` | 51676179970 | push (branch) | 2026-12-24T22:12:10Z | **NO_MAIN_RUN / PROVISIONAL (never started)** |

All four logs: `##[error]` 0, `##[warning]` 0, `Traceback` 0.

## Evidence per row

### 1 quick-guess-ml.yml — run 51745483107 (head 422a22f100) — GREEN_VERIFIED_ZERO_OUTPUT
- `2026-12-25T07:14:55.5073996Z [QuickGuess] Rebuilt stats from history: 384 resolved, 139 correct (36.2%), 15 symbols, 6 horizons`
- `2026-12-25T07:14:55.5074499Z [QuickGuess] HOLD MODE ACTIVE on startup: accuracy 36.2% < 50% threshold`
- `2026-12-25T07:14:55.5077186Z Predictions: 0`
- `2026-12-25T07:15:03.4440938Z Pushed successfully on attempt 1`

The workflow ran its cycle, trained (`Retrain accuracy: 36.2% -> 36.2%`), and deliberately emitted 0 predictions because the
model's resolved-outcome accuracy (36.2%, 139/384) is below its own 50% hold threshold. Green is correct for the *workflow*
(it did what it is designed to do); the strategy itself is the finding: 36.2% is worse than a coin flip, so the ML agent is
in permanent hold mode and produces nothing. Not a workflow defect, and not filed as one.

### 2 realtime-challenge.yml — run 51751823671 (head 1dbc8538be) — GREEN_VERIFIED
- `2026-12-25T08:02:28.9883890Z mark: no open positions`
- `2026-12-25T08:02:33.5430228Z open: took 3 — DOGEUSDT@0.05069014, LINKUSDT@7.966593, XRPUSDT@0.8206641`
- `2026-12-25T08:02:33.6475950Z wrote data/realtime_challenge/buffy_summary.json`
- `2026-12-25T08:02:34.0977991Z [main fcedd5d2] realtime-challenge: cycle [skip ci]`
- `2026-12-25T08:02:34.0978674Z  2 files changed, 153 insertions(+), 4 deletions(-)`
- `2026-12-25T08:02:40.3673655Z Pushed successfully on attempt 1`

Real cycle: marked positions, opened 3, wrote the summary, committed fcedd5d2 and pushed on attempt 1 (safe_push.sh).
Market data fell back to `data-api.binance.vision` (`primary https://api.binance.com/api/v3 unreachable`).
**Finding (not a workflow defect):** the book this workflow maintains is deeply negative — the summary it wrote in this run
says `n_closed: 1090`, `win_rate_pct: 33.7`, `net_pnl_usd: -8324.5`, `return_on_book_pct: -83.245`, exits
`STOP 477 / TIME 320 / TARGET 293`. This is the repo's only cost-inclusive forward test, and it is down 83% of its book.

### 3 schedule-guard-gate.yml — run 51744016910 (head 9e2cf6a87d) — GREEN_VERIFIED
- `2026-12-25T07:02:36.0135496Z schedule guards: 434 workflows scanned, 20 event.schedule guards, 20 outputs-form guards (20 parsed-field comparisons in text, 0 unknown schedule-output fields, 1 other job-output comparisons), 0 findings`
- `2026-12-25T07:02:36.9052653Z 38 passed in 0.58s`

Lint ran over 434 workflows with 0 findings and the invariant test suite passed 38/38. (Its `cache: pip` did restore:
`Cache restored from key: setup-python-Linux-x64-26.04-Ubuntu-python-3.11.18-pip-cc109be…`.)

### 4 strategy-performance-no-regression.yml — NO_MAIN_RUN / PROVISIONAL
- Its own runs endpoint returns `total_count: 6` and **no run on `main`** (all runs are `push`/`pull_request` on feature branches).
- Latest run 51676179970 (2026-12-24T22:12:10Z, push, `fix/worktree-rm-guard`, conclusion `failure`):
  `created_at == run_started_at == updated_at` (2026-12-24T22:12:10Z) and `gh run view --log` returns
  `failed to get run log: log not found` → the run never started (jobs=0), so it is UPSTREAM, not a workflow defect.
- The corpus row's stored run (48265950286, 2026-12-09, failure) is stale; the workflow itself is `state: active`.
- Verdict for the badge: cannot be confirmed green (no main run exists); cannot be called red either. PROVISIONAL.

## What I did NOT do
- Did not modify any workflow YAML, open or merge any PR, or push to the application repo.
- Did not post issue/PR comments.
- Did not adjudicate the other 5 unbadged candidates (ai-tournament-pipeline, send-accountability-reminders, torontoevent-algorithm-refresh, real_2hour_challenge, quant-auditor-fast-pr) nor the rest of the placeholder backlog (~150 rows in `data/workflows.json`); this tick covers 4 rows only.
- `data/*.json` untouched (generator-owned).

## Transport note
At tick start the shared REST core pool was exhausted (`X-RateLimit-Remaining: 0`, reset 08:09:38Z); work resumed after the
reset by sleeping in the foreground shell, per the quota-guard skill. Runs and logs cost 1 core each.
