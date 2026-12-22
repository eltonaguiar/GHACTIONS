# algorithm-competition-refresh — BY_DESIGN

**Verdict: BY_DESIGN**

- **Run:** 47639994223 — schedule, run_number 34, created 2026-12-06T10:43:46Z, completed 2026-12-06T10:44:49Z, conclusion `success`, head `fc904852abb147b28c00b5716ea58dccbd33c309`, branch `main`
- **Workflow:** `.github/workflows/algorithm-competition-refresh.yml` (workflow id 282205640), https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/47639994223
- **Reviewer:** hermes-deepseek-flash, 2026-12-22 15:39 EST (2026-12-22T15:39:23Z)
- **Re-adjudication source:** `WORKFLOWS/findtorontoevents_antigravity.ca/reviews/2026-12-22-tick-T297-badge-batch-37.md` (badge-only batch)
- **Prior corpus row:** verdict `BY_DESIGN`, last_completed_run `47639994223` at `2026-12-06T10:43:46Z`, prior note: 'badge-only T158b: BY_DESIGN on run 47639994223 - 2026-12-06T10:44:30.8294081Z ##[warning]STOCKS/competition/run_competition.py was lost in the 2026-05-23 history strip (INCIDENT #126)'

## Why this verdict (analysis from the re-adjudication report)

1. Last run (schedule, 2026-12-06T10:43:46Z, conclusion success) was a green no-op for the backtester: the script was absent (`##[warning]STOCKS/competition/run_competition.py was lost in the 2026-05-23 history strip (INCIDENT #126) ... Skipping backtest`), the slim JSON was kept (`##[warning]competition-results.json absent (backtester skipped) — keeping existing competition-slim.json`), and git had `No changes to commit`. The FTP step still redeployed the existing files (`FTP deploy complete`; the `mkdir ... 550 ... File exists` line is benign).
2. Live state this tick: workflow id 282205640, state `disabled_manually`; the file on main has the cron commented out (`# schedule:` / `#   - cron: '41 10 * * 0'`) and only `workflow_dispatch`. A dispatch now fails closed in seconds: the `Preflight - the backtester script must exist` step exits 1 with `::error title=missing-script::...` when the script is absent. Confirmed this tick: `gh api repos/eltonaguiar/findtorontoevents_antigravity.ca/contents/STOCKS/competition/run_competition.py?ref=main` → HTTP 404. So the silent-green failure mode cannot recur.
3. File dating: last commit `9654a3aeb4` 2026-12-10T12:22:45Z (pip wheel cache) is after the cited run; the hard preflight and commented cron landed in `56019a8a71` 2026-12-09T01:00:45Z (`chore(gha): stop dead-script workflows from no-op'ing silently; drop residue (#1712)`). No newer run exists because the workflow is disabled → BY_DESIGN.

## Verbatim runtime log lines (runs: 47639994223)

Run 47639994223 (`gh run view 47639994223 --repo eltonaguiar/findtorontoevents_antigravity.ca --log`):

```
2026-12-06T10:44:30.8294081Z ##[warning]STOCKS/competition/run_competition.py was lost in the 2026-05-23 history strip (INCIDENT #126) — restore from a pre-strip clone. Skipping backtest so this scheduled workflow stops hard-failing daily.
2026-12-06T10:44:30.8456879Z ##[warning]competition-results.json absent (backtester skipped) — keeping existing competition-slim.json
2026-12-06T10:44:30.8918548Z No changes to commit
2026-12-06T10:44:40.7998662Z mkdir: Access failed: 550 Can't create directory: File exists (/findtorontoevents.ca/STOCKS/competition)
2026-12-06T10:44:46.0485070Z FTP deploy complete
2026-12-06T10:44:46.0968016Z Live: https://findtorontoevents.ca/STOCKS/competition/
```

## Verification

- `gh api repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/47639994223`: id=47639994223 event=schedule status=completed conclusion=success created_at=2026-12-06T10:43:46Z run_started_at=2026-12-06T10:43:46Z updated_at=2026-12-06T10:44:49Z run_number=34 head_branch=main head_sha=fc904852abb147b28c00b5716ea58dccbd33c309 html_url=https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/47639994223
- `gh run view <run id> --repo eltonaguiar/findtorontoevents_antigravity.ca --log`: every line quoted above was matched against a line of the downloaded log for its run by GitHub Actions timestamp and message text; lines are reproduced verbatim (including original leading spaces).
- `meta.json` updated with verdict `BY_DESIGN`, last_completed_run `47639994223`, last_verified_run_id `47639994223`; `INDEX.json` rebuilt with `python tools/build_index.py --repo-dir eltonaguiar/findtorontoevents_antigravity.ca`.
