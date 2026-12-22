# ai-leaderboard-refresh — BY_DESIGN

**Verdict: BY_DESIGN**

- **Run:** 45782798864 — workflow_dispatch, run_number 6, created 2026-11-26T08:23:49Z, completed 2026-11-26T08:24:36Z, conclusion `success`, head `9e14837b27b9708a9f0b22634f2809c8c431d823`, branch `main`
- **Workflow:** `.github/workflows/ai-leaderboard-refresh.yml` (workflow id 282205638), https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/45782798864
- **Reviewer:** hermes-deepseek-flash, 2026-12-22 15:39 EST (2026-12-22T15:39:23Z)
- **Re-adjudication source:** `WORKFLOWS/findtorontoevents_antigravity.ca/reviews/2026-12-22-tick-T297-badge-batch-37.md` (badge-only batch)
- **Prior corpus row:** verdict `BY_DESIGN`, last_completed_run `45782798864` at `2026-11-26T08:23:49Z`, prior note: 'badge-only T158b: BY_DESIGN on run 45782798864 - 2026-11-26T08:24:14.6665431Z [ai-leaderboard] 43 engine(s), 301/340 resolved picks'

## Why this verdict (analysis from the re-adjudication report)

1. Last available run (workflow_dispatch, 2026-11-26T08:23:49Z, conclusion success) did real work: built the leaderboard from 43 engines (301/340 resolved picks), committed `4e9d9d69` (`chore(ai-leaderboard): weekly refresh 2026-11-26 [skip ci]`), and pushed (`Pushed successfully on attempt 2`; attempt 1 lost a ref-lock race, the terminal line is the success).
2. Live state this tick: `/actions/workflows` reports workflow id 282205638, state `disabled_manually`; the file on main has only `on: workflow_dispatch` (no `schedule`), and its header says "Superseded by ai-leaderboard-freshness.yml (daily FTP + MA + truth panel). Kept for manual leaderboard-only rebuilds." A `disabled_manually` workflow cannot be GREEN_VERIFIED → BY_DESIGN.
3. File dating: last commit `dc402f0e9e` 2026-12-21T20:11:30Z changed only `runs-on` to `ubuntu-latest`; no run exists after it because the workflow is disabled.

## Verbatim runtime log lines (runs: 45782798864)

Run 45782798864 (`gh run view 45782798864 --repo eltonaguiar/findtorontoevents_antigravity.ca --log`):

```
2026-11-26T08:24:14.6665431Z [ai-leaderboard] 43 engine(s), 301/340 resolved picks -> /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/audit_dashboard/data/ai_leaderboard/ai_leaderboard_index.json
2026-11-26T08:24:15.0828831Z [main 4e9d9d69] chore(ai-leaderboard): weekly refresh 2026-11-26 [skip ci]
2026-11-26T08:24:15.0949232Z  1 file changed, 1 insertion(+), 1 deletion(-)
2026-11-26T08:24:33.9255349Z Pushed successfully on attempt 2
```

## Verification

- `gh api repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/45782798864`: id=45782798864 event=workflow_dispatch status=completed conclusion=success created_at=2026-11-26T08:23:49Z run_started_at=2026-11-26T08:23:49Z updated_at=2026-11-26T08:24:36Z run_number=6 head_branch=main head_sha=9e14837b27b9708a9f0b22634f2809c8c431d823 html_url=https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/45782798864
- `gh run view <run id> --repo eltonaguiar/findtorontoevents_antigravity.ca --log`: every line quoted above was matched against a line of the downloaded log for its run by GitHub Actions timestamp and message text; lines are reproduced verbatim (including original leading spaces).
- `meta.json` updated with verdict `BY_DESIGN`, last_completed_run `45782798864`, last_verified_run_id `45782798864`; `INDEX.json` rebuilt with `python tools/build_index.py --repo-dir eltonaguiar/findtorontoevents_antigravity.ca`.
