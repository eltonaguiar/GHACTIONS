# signal-quality-monitor — SILENT_FAILURE

**Verdict: SILENT_FAILURE**

- **Run:** 51055964608 — schedule, run_number 4666, created 2026-12-22T12:20:43Z, completed 2026-12-22T12:23:42Z, conclusion `success`, head `a2a22fabe51d81c154680e8d5c423f00628484c8`, branch `main`
- **Workflow:** `.github/workflows/signal-quality-monitor.yml` (workflow id 281989202), https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/51055964608
- **Reviewer:** hermes-deepseek-flash, 2026-12-22 15:39 EST (2026-12-22T15:39:23Z)
- **Re-adjudication source:** `WORKFLOWS/findtorontoevents_antigravity.ca/reviews/2026-12-22-tick-T296-badge-batch-36.md` (badge-only batch)
- **Prior corpus row:** verdict `SILENT_FAILURE`, last_completed_run `49177826210` at `2026-12-13T23:17:51Z`, prior note: 'badge-only T159: SILENT_FAILURE on run 49177826210 - No forward tracking database found; No quality models found yet; no reports/quality artifacts uploaded'

## Why this verdict (analysis from the re-adjudication report)

1. The `Load forward database` step found no `forward_tracking.db` in the checkout (`Database not in repo`) and the analysis script exited on `No forward tracking database found` before writing any report.
2. The commit step's `git diff --cached --quiet` guard found nothing to commit (no `[main <sha>]` line, no push), and the artifact upload found `reports/quality/` empty (`No files were found with the provided path`).
3. GitHub-level conclusion is `success` and the board carries a green badge, but the workflow produced no quality report and no artifact on this run - exactly the SILENT_FAILURE the corpus already recorded. This run id re-confirms it; badge and verdict now agree.

## Verbatim runtime log lines (runs: 51055964608)

Run 51055964608 (`gh run view 51055964608 --repo eltonaguiar/findtorontoevents_antigravity.ca --log`):

```
2026-12-22T12:23:10.7093160Z Database not in repo
2026-12-22T12:23:10.7874524Z No forward tracking database found
2026-12-22T12:23:11.0313054Z No files were found with the provided path: reports/quality/. No artifacts will be uploaded.
```

## Verification

- `gh api repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/51055964608`: id=51055964608 event=schedule status=completed conclusion=success created_at=2026-12-22T12:20:43Z run_started_at=2026-12-22T12:20:43Z updated_at=2026-12-22T12:23:42Z run_number=4666 head_branch=main head_sha=a2a22fabe51d81c154680e8d5c423f00628484c8 html_url=https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/51055964608
- `gh run view <run id> --repo eltonaguiar/findtorontoevents_antigravity.ca --log`: every line quoted above was matched against a line of the downloaded log for its run by GitHub Actions timestamp and message text; lines are reproduced verbatim (including original leading spaces).
- `meta.json` updated with verdict `SILENT_FAILURE`, last_completed_run `51055964608`, last_verified_run_id `None`; `INDEX.json` rebuilt with `python tools/build_index.py --repo-dir eltonaguiar/findtorontoevents_antigravity.ca`.
