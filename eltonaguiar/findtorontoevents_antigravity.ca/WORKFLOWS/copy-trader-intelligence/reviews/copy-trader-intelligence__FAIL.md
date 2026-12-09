# Review stub — `copy-trader-intelligence.yml`

| field | value |
|---|---|
| workflow | `copy-trader-intelligence.yml` (Copy Trader Intelligence) |
| trigger | `schedule` `53 * * * *` + `workflow_dispatch` |
| runs (sweep) | 252 |
| FAIL signatures | timeout:19, traceback:5, failed_step:5 (avg 26.8 min/run) |

## Run evidence
- **Run 48181328790** (schedule, conclusion **failure**, created **2026-12-08 22:54Z**, num 6937). Job `copy-trader-scan` (id 147917648561) failed. Failing step **14 "Commit all data changes"** (all 13 prior steps success, incl. step 6 "Step 2a: main pipeline"). Log tail:
  ```
  === Index-only push attempt 1/8 (budget 1500s) ===
  fetched origin/main in 419s (blobless)
  ##[error]Process completed with exit code 1.
  ```
  → the push/commit step exhausted its budget/failed on the fetch+push (419s for the blobless fetch — the 6GB tree), surfacing as a failed step.
- Historical: run **47997918529** documented `NameError: name 'bx_picks' is not defined` at `main.py:492` (fixed 2026-12-08, see `2026-12-08-copy-trader-bx-picks-nameerror.md`). Tracebacks in this lane were the producer `main.py` crash before the merge guard existed.
- Runs average 26.8 min; sweep counted 19 timeouts in 252 runs.

## YAML facts
- `timeout-minutes: 65` (job `copy-trader-scan`); step timeouts: step 2a 35m, step 2b 10m, step 2c 2m, step 4 5m, technical_analyzer 5m.
- **No** `actions/cache`; `setup-python` has no `cache:` key (only `update-environment`).
- Concurrency: group `copy-trader-intelligence`, `cancel-in-progress: false`, **`queue: max`**.
- `permissions: contents: write`; producer steps 2a/2b use `if: always()` + `continue-on-error` so a crash still reaches commit.

## Root cause
- **Flaky/long commit+push** (step 14) on a large repo: the blobless fetch took 419s and the `safe_commit_push.sh` retry loop (budget 1500s) still failed → run red. This matches sweep `failed_step:5` + `timeout:19` (the 65-min job / 1500s push budget is tight for a 6GB tree).
- Historical tracebacks were the `main.py` `bx_picks` NameError (producer crash); fixed already.

## Draft fix (exact changes)
- **Raise the push fetch budget**: in step 14 env, increase `MAX_TOTAL_SECONDS` 1500 → 2400 and `GIT_NET_TIMEOUT` 600 → 900 (a single full-fetch fallback alone is 600s; the measured blobless fetch is 419s and can be slower under load).
- **Add pip cache**: `cache: 'pip'` on `setup-python` to shave the repeated `pip install requests pymysql` and reduce contention with the 65-min ceiling.
- (Optional) Lower the job to `timeout-minutes: 80` only if the push budget is raised proportionally; otherwise keep 65.

Disposition: **fix** (push budget). Evidence-based; no invented signatures.
