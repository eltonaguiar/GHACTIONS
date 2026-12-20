# badge-only batch-28 - `poc-picks-checkpoint`

- run: [45783318792](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/45783318792)
- event: workflow_dispatch created `2026-11-26T08:27:31Z` (conclusion: success, run 5, head d0fd73b6fdaa6249c8ced048a6006f7c2f43c51f)
- **Verdict:** GREEN_BADGE_CORE_STEP_FAILED — not verified
- cited (runtime log line, verbatim): `2026-11-26T08:29:00.9797673Z Traceback (most recent call last):`
- cited (runtime log line, verbatim): `2026-11-26T08:29:00.9804783Z ModuleNotFoundError: No module named 'tools'`
- cited (runtime log line, verbatim): `2026-11-26T08:29:00.9804448Z   File "/home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/tools/resolve_poc_picks.py", line 22, in <module>`
- cited (runtime log line, verbatim): `2026-11-26T08:29:00.9804024Z     from tools.db_env import get_stocks_creds  # noqa: E402`
- supporting: `2026-11-26T08:29:00.9575407Z python3 tools/resolve_poc_picks.py | tee /tmp/poc_verdict.txt`
- supporting: `2026-11-26T08:29:01.3887390Z [main 10baaffe] chore(poc): 2-week checkpoint verdict 2026-11-26 [skip ci]`
- supporting: `2026-11-26T08:29:06.6193163Z Pushed successfully on attempt 1`
- analysis: The core step `resolve_poc_picks.py` crashed with `ModuleNotFoundError: No module named 'tools'` at import time. No verdict content was produced — there is no output from `cat /tmp/poc_verdict.txt` anywhere in the log. The pipeline exit code was 0 because `tee` masked the python failure (no `set -o pipefail`), so the subsequent `git add`/`git commit`/`safe_push.sh` steps proceeded and pushed an empty/invalid `reports/POC_CHECKPOINT_VERDICT.md`. The green badge (`conclusion: success`) does not reflect a valid verdict.
- note: run id resolved from this workflow's own `poc-picks-checkpoint.yml` runs endpoint (`/actions/workflows/poc-picks-checkpoint.yml/runs`, per_page=5). All 5 retained runs show `success` but run 5 (id 45783318792) contains the `ModuleNotFoundError` — the sweep's `module_not_found` flag IS reproducible from live run history.
- reviewer: hermes-deepseek-flash 2026-12-20 07:42 EST
