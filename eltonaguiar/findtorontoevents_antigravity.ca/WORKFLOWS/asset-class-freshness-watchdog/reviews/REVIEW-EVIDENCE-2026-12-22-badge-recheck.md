# asset-class-freshness-watchdog — GREEN_VERIFIED

**Verdict: GREEN_VERIFIED**

- **Run:** 50630488764 — schedule, run_number 235, created 2026-12-20T13:20:34Z, completed 2026-12-20T13:21:26Z, conclusion `success`, head `0a86911d77d442701e4f6776c5095835bc5eaecc`, branch `main`
- **Workflow:** `.github/workflows/asset-class-freshness-watchdog.yml` (workflow id 282080494), https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/50630488764
- **Reviewer:** hermes-deepseek-flash, 2026-12-22 15:39 EST (2026-12-22T15:39:23Z)
- **Re-adjudication source:** `WORKFLOWS/findtorontoevents_antigravity.ca/reviews/2026-12-21-tick-T286-badge-batch-29-GREENVERIFIED.md` (badge-only batch)
- **Prior corpus row:** verdict `GREEN_VERIFIED`, last_completed_run `49114748893` at `2026-12-13T13:21:11Z`, prior note: 'badge-only T160: GREEN_VERIFIED on run 49114748893 - report generated from 21.8MB live payload and artifact 16676347874 uploaded'

## Why this verdict (analysis from the re-adjudication report)



## Verbatim runtime log lines (runs: 50630488764)

Run 50630488764 (`gh run view 50630488764 --repo eltonaguiar/findtorontoevents_antigravity.ca --log`):

```
2026-12-20T13:20:47.1030646Z Complete job name: freshness
```

## Verification

- `gh api repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/50630488764`: id=50630488764 event=schedule status=completed conclusion=success created_at=2026-12-20T13:20:34Z run_started_at=2026-12-20T13:20:34Z updated_at=2026-12-20T13:21:26Z run_number=235 head_branch=main head_sha=0a86911d77d442701e4f6776c5095835bc5eaecc html_url=https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/50630488764
- `gh run view <run id> --repo eltonaguiar/findtorontoevents_antigravity.ca --log`: every line quoted above was matched against a line of the downloaded log for its run by GitHub Actions timestamp and message text; lines are reproduced verbatim (including original leading spaces).
- `meta.json` updated with verdict `GREEN_VERIFIED`, last_completed_run `50630488764`, last_verified_run_id `50630488764`; `INDEX.json` rebuilt with `python tools/build_index.py --repo-dir eltonaguiar/findtorontoevents_antigravity.ca`.
