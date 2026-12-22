# feature-stability-check — GREEN_VERIFIED

**Verdict: GREEN_VERIFIED**

- **Run:** 50744958021 — schedule, run_number 38, created 2026-12-21T06:41:29Z, completed 2026-12-21T09:34:46Z, conclusion `success`, head `ed5772c3ee0f4ba7ad10d2c0d6cea2fdd0e50741`, branch `main`
- **Workflow:** `.github/workflows/feature-stability-check.yml` (workflow id 282205675), https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/50744958021
- **Reviewer:** hermes-deepseek-flash, 2026-12-22 15:39 EST (2026-12-22T15:39:23Z)
- **Re-adjudication source:** `WORKFLOWS/findtorontoevents_antigravity.ca/reviews/2026-12-21-tick-T288-badge-batch-31-SILENT_FAILURE.md` (badge-only batch)
- **Prior corpus row:** verdict `GREEN_VERIFIED`, last_completed_run `47766421999` at `2026-12-07T06:47:16Z`, prior note: 'badge-only T158: GREEN_VERIFIED on run 47766421999 - [main 19728f23] feature-stability: weekly analysis 2026-12-07 [skip ci] / 6 files changed, 197 insertions(+), '

## Why this verdict (analysis from the re-adjudication report)

Weekly feature stability analysis ran: 5 training cycles, 8 stable, 2 unstable features, 1 redundant pair, 34 of 37 features recommended for removal (many `dead for 39 consecutive reports`); committed 6 files (`344e0669`) and pushed. Its stored `latest/REVIEW.md` said PROVISIONAL_GREEN (pending log re-check); this log confirms real work. Content note: report only - the 34 dead features are recommended for removal, not removed.

## Verbatim runtime log lines (runs: 50744958021)

Run 50744958021 (`gh run view 50744958021 --repo eltonaguiar/findtorontoevents_antigravity.ca --log`):

```
2026-12-21T09:34:39.2443188Z FEATURE STABILITY MONITOR -- Full Analysis
2026-12-21T09:34:39.2444524Z [feature_stability] Stability: 5 cycles, 8 stable, 2 unstable
2026-12-21T09:34:39.2449438Z   Dead features to remove:   34
2026-12-21T09:34:39.2479074Z WARNING: 2 unstable features, 34 removals recommended
2026-12-21T09:34:39.3417569Z [main 344e0669] feature-stability: weekly analysis 2026-12-21 [skip ci]
2026-12-21T09:34:39.3418058Z  6 files changed, 222 insertions(+), 194 deletions(-)
2026-12-21T09:34:44.5724046Z Pushed successfully on attempt 1
```

## Verification

- `gh api repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/50744958021`: id=50744958021 event=schedule status=completed conclusion=success created_at=2026-12-21T06:41:29Z run_started_at=2026-12-21T06:41:29Z updated_at=2026-12-21T09:34:46Z run_number=38 head_branch=main head_sha=ed5772c3ee0f4ba7ad10d2c0d6cea2fdd0e50741 html_url=https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/50744958021
- `gh run view <run id> --repo eltonaguiar/findtorontoevents_antigravity.ca --log`: every line quoted above was matched against a line of the downloaded log for its run by GitHub Actions timestamp and message text; lines are reproduced verbatim (including original leading spaces).
- `meta.json` updated with verdict `GREEN_VERIFIED`, last_completed_run `50744958021`, last_verified_run_id `50744958021`; `INDEX.json` rebuilt with `python tools/build_index.py --repo-dir eltonaguiar/findtorontoevents_antigravity.ca`.
