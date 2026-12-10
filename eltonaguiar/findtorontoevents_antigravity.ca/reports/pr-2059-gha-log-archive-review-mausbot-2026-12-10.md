# PR #2059 — GHA log archive review

**Review date:** 2026-12-10 UTC  
**Reviewed head:** `09c3ed0bb9a4b914c749ed750606ae010666081a`  
**Verdict:** **NEEDS CHANGES** — do not merge yet. This is review-only evidence; no workflow code was changed, no PR review was posted, and no merge was performed.

## Findings

1. **P1 — Redaction does not make public log commits safe.** The helper scrubs a fixed set of token/key patterns ([`tools/gha_log_archive.py` lines 38–48](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/09c3ed0bb9a4b914c749ed750606ae010666081a/tools/gha_log_archive.py#L38-L48)), but unrecognized credential formats or sensitive output can remain. The workflow commits the log directory to `main` ([`.github/workflows/gha-log-archive.yml` lines 62–65](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/09c3ed0bb9a4b914c749ed750606ae010666081a/.github/workflows/gha-log-archive.yml#L62-L65)); GitHub reported the target repository as public (`private=false`). Prefer access-controlled storage with explicit retention, or do not archive raw logs in this repository.

2. **P1 — Archive failures still exit successfully.** The helper counts HTTP and other per-run failures, but line 234 returns `0` in either branch ([`tools/gha_log_archive.py` lines 208–234](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/09c3ed0bb9a4b914c749ed750606ae010666081a/tools/gha_log_archive.py#L208-L234)). The workflow also has a bounded push loop with no post-loop failure check and ignores rebase errors (`|| true`) ([workflow lines 66–71](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/09c3ed0bb9a4b914c749ed750606ae010666081a/.github/workflows/gha-log-archive.yml#L66-L71)). Propagate failed downloads and fail if all pushes fail or rebase fails.

3. **P1 — The scan can silently omit runs still inside the requested window.** `recent_runs` stops after six pages of 100 and processes newest-first ([`tools/gha_log_archive.py` lines 98–113](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/09c3ed0bb9a4b914c749ed750606ae010666081a/tools/gha_log_archive.py#L98-L113)). If more than 600 runs fall within `--days`, older runs in that window are never considered. Paginate until the cutoff and persist a cursor/backlog state.

4. **P2 — Rerun attempts are skipped after the first archive.** Deduplication is keyed only by run ID ([`tools/gha_log_archive.py` lines 192–204](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/09c3ed0bb9a4b914c749ed750606ae010666081a/tools/gha_log_archive.py#L192-L204)); a later attempt for the same run will be treated as already archived. Include `run_attempt` in state and archive identity.

5. **P2 — Every log-archive 404 is recorded as a confirmed zero-job run.** Any HTTP 404 is labeled “zero-job / startup failure” and written as a no-logs record ([`tools/gha_log_archive.py` lines 125–138](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/09c3ed0bb9a4b914c749ed750606ae010666081a/tools/gha_log_archive.py#L125-L138)); the code does not verify that cause. Record the status as “logs unavailable” unless zero-job status is independently confirmed.

6. **P2 — The workflow pins checkout below the repository floor.** The new workflow uses `actions/checkout@v5` at line 40 ([workflow line 40](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/09c3ed0bb9a4b914c749ed750606ae010666081a/.github/workflows/gha-log-archive.yml#L40)). Run [48569836562, job 149234519901](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48569836562/job/149234519901) failed in the pin-floor ratchet: downloaded job-log lines 373–380 state `.github/workflows/gha-log-archive.yml:40 pins actions/checkout@v5 (floor v7)`. Pin the required v7 action.

## Current PR state at review

The PR is open at the reviewed head. The latest refresh returned mergeability unknown (`mergeable=null`, `mergeable_state=unknown`). Check run [48569836562](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48569836562) failed; [test (3.12), run 48569836167](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48569836167/job/149234737548) was still in progress. Do not treat the passing checks as overall green while these failures/pending checks remain.
