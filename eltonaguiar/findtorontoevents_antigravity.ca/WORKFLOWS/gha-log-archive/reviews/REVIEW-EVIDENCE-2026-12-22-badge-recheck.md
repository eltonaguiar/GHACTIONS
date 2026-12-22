# gha-log-archive — GREEN_VERIFIED

**Verdict: GREEN_VERIFIED**

- **Run:** 51050121734 — schedule, run_number 565, created 2026-12-22T11:50:32Z, completed 2026-12-22T11:51:34Z, conclusion `success`, head `d746f7eb406eecd99944f98fc44f85d7737889c9`, branch `main`
- **Workflow:** `.github/workflows/gha-log-archive.yml` (workflow id 448534385), https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/51050121734
- **Reviewer:** hermes-deepseek-flash, 2026-12-22 15:39 EST (2026-12-22T15:39:23Z)
- **Re-adjudication source:** `WORKFLOWS/findtorontoevents_antigravity.ca/reviews/2026-12-22-tick-T296-badge-batch-36.md` (badge-only batch)
- **Prior corpus row:** verdict `GREEN_VERIFIED`, last_completed_run `49187855982` at `2026-12-14T00:52:13Z`, prior note: "T163 badge-only: GREEN_VERIFIED on scheduled main run 49187855982 (2026-12-14T00:52Z, sha d111065f). Archived 3 new run logs and committed: '[main 3a2ea41f9] chore(gha_logs): archive run logs [skip ci]' + '5 files changed, 3058 insertions(+"

## Why this verdict (analysis from the re-adjudication report)

1. The archive walker saw `600 runs in the last 3d, 0 not archived yet` - the backlog was already fully archived, so `archived 0 new run(s); 0 failed`.
2. The index stands at 3,614 entries with 2,405 zero-job runs having no logs to archive; the runner emitted both notices (`##[notice]nothing new to commit`, `##[notice]index has 3614 runs, 2405 of them zero-job`) - notice-only, nothing to commit is the manifest working as designed.

## Verbatim runtime log lines (runs: 51050121734)

Run 51050121734 (`gh run view 51050121734 --repo eltonaguiar/findtorontoevents_antigravity.ca --log`):

```
2026-12-22T11:51:30.5688351Z 600 runs in the last 3d, 0 not archived yet
2026-12-22T11:51:30.5689039Z archived 0 new run(s); 0 failed; index has 3614 entries
2026-12-22T11:51:31.0437727Z ##[notice]nothing new to commit
2026-12-22T11:51:31.0861576Z ##[notice]index has 3614 runs, 2405 of them zero-job (no logs exist)
```

## Verification

- `gh api repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/51050121734`: id=51050121734 event=schedule status=completed conclusion=success created_at=2026-12-22T11:50:32Z run_started_at=2026-12-22T11:50:32Z updated_at=2026-12-22T11:51:34Z run_number=565 head_branch=main head_sha=d746f7eb406eecd99944f98fc44f85d7737889c9 html_url=https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/51050121734
- `gh run view <run id> --repo eltonaguiar/findtorontoevents_antigravity.ca --log`: every line quoted above was matched against a line of the downloaded log for its run by GitHub Actions timestamp and message text; lines are reproduced verbatim (including original leading spaces).
- `meta.json` updated with verdict `GREEN_VERIFIED`, last_completed_run `51050121734`, last_verified_run_id `51050121734`; `INDEX.json` rebuilt with `python tools/build_index.py --repo-dir eltonaguiar/findtorontoevents_antigravity.ca`.
