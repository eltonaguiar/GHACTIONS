# PR 1964: audit-dashboard research-tree 3-day cutoff never fired

Reviewed 2026-12-10 (second pass), PR head `76a52d012006878608439bd4aa1fe39cc640b87a`.
Verdict: **CLEAN — merge** (single file, all checks green, defect still present on `main`).
This is a review; no merge was performed by this pass. Author is `eltonaguiar`.

## 1. Claimed defect and whether it is still on main

Claim: the 3-day research cutoff in `upload_research_tree()` never skipped anything because
it tested `rel.parts[0].startswith("run_")`, while the tree is
`research/asset_class/<class>/run_<date>T<time>Z/<file>` — so `rel.parts[0]` is an asset
class (`bond`, `crypto`, …), never `run_*`.

Confirmed on `main` (`3b5b7c33d9`): `.github/workflows/audit-dashboard.yml` still contains

```python
if not upload_all and rel.parts and rel.parts[0].startswith("run_"):
    run_date = rel.parts[0][4:14]
```

Confirmed tree shape in the repo (e.g. `research/asset_class/bond/run_2026-05-11T17-46-50Z/…`).

Observed effect, run [48471564556](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48471564556)
(2026-12-10 04:23–05:40Z, `generate-and-deploy`):

- log line 15801: `[torontoevent.net] research/asset_class deployed: uploaded=3220 skipped_old=0`
- log line 18417: `[tdotevent.ca] research/asset_class deployed: uploaded=3220 skipped_old=0`
- log line 19113: `[findtorontoevents.ca] research artifact deploy failed (non-fatal): timed out`
- log line 19115: `[findtorontoevents.ca] deploy raised OSError: cannot read from timed out object`
- log line 19145: `##[error][findtorontoevents.ca] this target did not publish this run's payload`

So the cutoff is dead, 3220 historical files are re-uploaded to all three hosts every hour,
and the third host times out mid-tree and fails the run.

## 2. Does it fix it

Yes, in two independent ways:

1. `run_dir = next((p for p in rel.parts[:-1] if p.startswith("run_")), None)` finds the run
   directory at any depth, and still requires `len(run_dir) >= 14` before slicing the date.
   The date slice `run_dir[4:14]` yields `YYYY-MM-DD` for `run_YYYY-MM-DDTHH-MM-SSZ`, and the
   string comparison against `cutoff_date` is valid ISO ordering. Files with no `run_` dir in
   their parent path are still uploaded (small, intended).
2. It guards the `all-dashboards.html` cwd/upload and `ftp.quit()` in all three deploy
   functions. In 48471564556 the dead FTP session made the previously unguarded
   `all-dashboards.html` cwd raise after the payload had already been size-verified — exactly
   the false "did not publish this run's payload" the PR describes.

## 3. Risks

- First run after merge still uploads the last 3 days of run dirs, not just today's; expected.
- `all-dashboards.html` failures become non-fatal, so a genuine regression on that one page
  no longer fails a target. It is an optional page, duplicated on other targets, and the
  payload is verified separately — acceptable trade for not masking a good deploy.
- No test covers this Python block; verification is by post-merge run log (`skipped_old > 0`
  and a shorter FTP step).

## 4. Duplicate

`duplicate_of: null`. This is the only open PR touching `.github/workflows/audit-dashboard.yml`;
`main` still has the broken line. A historical copy `GHACTIONS_2026-11-16/audit-dashboard.yml.pre-fix`
still contains the old code but is not executed.

## Checks at review time

All required checks SUCCESS (`test (3.12)`, actionlint, conflict-marker-scan, Gitleaks PR diff,
schedule-guards, runs-for-real, lint-masking); GitHub reported mergeability as computing at the
time of the query. No unresolved comments.
