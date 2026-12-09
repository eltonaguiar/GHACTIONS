# Review stub - momentum-tracker.yml

**Status:** SUSPECT (corpus failed_step:1). **Verdict:** Latest schedules green with healthy scan (735 tickers, 2 picks saved); sampled failed_step is the Dec-5 checkout-auth failure, recovered. Residual: commit loop silently drops output if all 3 push attempts fail (no `exit 1`).

## Trigger / config (local YAML)
- Cron: `50 * * * *` hourly (comment: reduced from */15), `workflow_dispatch` with `dry_run` boolean.
- Concurrency: group `momentum-tracker`, `cancel-in-progress: false`, no `queue:`.
- Job `momentum-scan`: `timeout-minutes: 10`, `contents: write`, python 3.11 (`cache: pip` hit in file is setup-python cache, not actions/cache), `continue-on-error` count 0.
- Steps: checkout (`GH_PAT || github.token`) -> setup-python -> `python alpha_engine/momentum_tracker.py [--dry-run] --verbose` (strict, no guard) -> Commit results (skipped on dry-run; adds state+picks JSONs `|| true`, 3-attempt pull-rebase/pull-merge + `safe_push.sh` loop, sleep 5) -> Print summary `if: always()` (inline python, `except: print('scan complete')` / `2>/dev/null || echo`) -> Notify on failure `if: failure()` (`bash .github/notify-failure.sh`).

## Signal (given + live)
- Corpus Q2: schedule 193 runs / 230min, failed_step:1.
- Latest 5: schedule success 48276094035 (2026-12-09T09:57:24Z main), 48265693732, 48256282400, 48248447410; push failure 48266135322 on `fix/ml-retrain-requirements-pin` = known 0-job phantom, ignored (1-line note).

## Evidence
- Latest run 48276094035 job 148206135843 success, log `probe/mom_latest.log` (416 lines): error grep = `40472/53252` files (false positive), YAML echo lines for `git pull`, and one real but recovered push race: `error: failed to push some refs to 'https://github.com/...'` at 09:58:07Z followed by fetch (`main -> FETCH_HEAD`, d08fe68ba..b662f6c8a) and eventual success (job conclusion success). Scanner healthy:
  - `Fetched 735 USDT tickers from Binance (data-api)`, `Found 735 USDT pairs`, `2 coins passed acceleration filters`, `Top scorer: FIDAUSDT (score=44.8, +12.4%, vol=4.3x)`, `Saved 2 momentum picks to .../momentum_tracker_picks.json`
- Latest failing SCHEDULE on main: 47501371895 (2026-12-05T08:53:15Z, also 47496296848 07:53:23Z) - Dec-5 auth mode: Checkout repository `##[error]fatal: could not read Username for 'https://github.com': terminal prompts disabled` x3, git exit 128 (`probe/mom_fail.log`). Secondary: `Notify on failure` step then itself failed `Process completed with exit code 127` (notify script/command not found in that era run).

## Root cause
- failed_step:1 sampled = checkout step (Dec-5 token/auth outage affecting whole fleet that morning), not the scanner. Since recovered - current YAML passes `GH_PAT || github.token` and latest checkouts/scans succeed.
- Latent silent-loss: Commit loop tries 3x (`safe_push.sh && break`, sleep 5) but has NO trailing `exit 1` if `push_ok` never set (unlike meta-strategy) - exhausted retries end the step with exit code of final `sleep` = 0, run stays green and that hour's picks are lost. Latest run needed only a retry, so not triggered in sample.

## Recovered?
- Yes for checkout/scanner: 4/4 latest schedules green, fresh picks committed. Push-exhaustion masking remains structurally.

## Disposition + draft fix
- SUSPECT/watch. Draft: (a) add `push_ok` flag + `exit 1` after loop (mirror meta-strategy pattern) so 3-failure exhaustion is a visible red, next hour supersedes anyway; (b) replace inline commit loop with `safe_commit_push.sh` for consistent budget/jitter (as smart-picks/obi already do); (c) verify `.github/notify-failure.sh` exists/executable - its exit 127 on failure path adds a second failed_step to already-red runs.
