# ai-leaderboard-freshness — GREEN_VERIFIED

**Verdict: GREEN_VERIFIED**

- **Run:** 50731124098 — schedule, run_number 206, created 2026-12-21T04:52:42Z, completed 2026-12-21T04:56:13Z, conclusion `success`, head `d1af059d29ab4907d1c365a63f45c2013254454b`, branch `main`
- **Workflow:** `.github/workflows/ai-leaderboard-freshness.yml` (workflow id 290186397), https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/50731124098
- **Reviewer:** hermes-deepseek-flash, 2026-12-22 15:39 EST (2026-12-22T15:39:23Z)
- **Re-adjudication source:** `WORKFLOWS/findtorontoevents_antigravity.ca/reviews/2026-12-21-tick-T286-badge-batch-29-GREENVERIFIED.md` (badge-only batch)
- **Prior corpus row:** verdict `GREEN_VERIFIED`, last_completed_run `49068797257` at `2026-12-13T04:52:40Z`, prior note: 'badge-only T160: GREEN_VERIFIED on run 49068797257 - 7+19 uploaded, 0 failed; commit 8e4dc186164'

## Why this verdict (analysis from the re-adjudication report)



## Verbatim runtime log lines (runs: 50731124098)

Run 50731124098 (`gh run view 50731124098 --repo eltonaguiar/findtorontoevents_antigravity.ca --log`):

```
2026-12-21T04:52:55.9632708Z Complete job name: refresh-and-deploy
```

## Verification

- `gh api repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/50731124098`: id=50731124098 event=schedule status=completed conclusion=success created_at=2026-12-21T04:52:42Z run_started_at=2026-12-21T04:52:42Z updated_at=2026-12-21T04:56:13Z run_number=206 head_branch=main head_sha=d1af059d29ab4907d1c365a63f45c2013254454b html_url=https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/50731124098
- `gh run view <run id> --repo eltonaguiar/findtorontoevents_antigravity.ca --log`: every line quoted above was matched against a line of the downloaded log for its run by GitHub Actions timestamp and message text; lines are reproduced verbatim (including original leading spaces).
- `meta.json` updated with verdict `GREEN_VERIFIED`, last_completed_run `50731124098`, last_verified_run_id `50731124098`; `INDEX.json` rebuilt with `python tools/build_index.py --repo-dir eltonaguiar/findtorontoevents_antigravity.ca`.
