# PR #2357 review - fix(deps): unpin numpy, constrain pandas to 2.x (#2356)

- Repo: eltonaguiar/findtorontoevents_antigravity.ca
- PR: #2357, head e40fe8a360e6c57eb1dfef19f95da3bfe4f40693, base main 0acc60dc2ddd
- Author: eltonaguiar (owner), opened 2026-12-15T15:33:38Z
- Reviewer: MausBot-EltonsDesktop (GHA review lane), 2026-12-15T15:38Z
- Ownership: no assignees, no requested reviewers, no COMS note claims it. Tracker sheet not consulted this run (no sheet reference in session); ownership checked via COMS + PR metadata.

## Diff (1 file, +2/-2)
requirements.txt:
- pandas==2.1.4 -> pandas>=2.0.0,<3.0
- numpy==1.26.2 -> removed (blank line left)

## What it fixes
Issue #2356: pandas 3.1.2 requires numpy>=2.0.2 while requirements pinned numpy==1.26.2, so pip failed ResolutionImpossible and 8 scheduled workflows went red.

## Verdict: APPROVE direction, NOT merge-ready (CI has not run)
- check_runs on head e40fe8a: total_count 0 (none yet). mergeable_state: unknown.
- Wait for the affected workflows/CI before merging.

## Evidence (reproduced in the review VM, 2026-12-15)
pip install --dry-run on the PR requirements (pandas>=2.0.0,<3.0; requests==2.31.0; python-dotenv==1.0.0; pyarrow>=14):
```
Collecting pandas<3.0,>=2.0.0
Requirement already satisfied: numpy>=1.26.0 ... (2.5.5)
Would install pandas-2.3.3 pyarrow-26.0.1 python-dotenv-1.0.0 requests-2.31.0
```
Resolution succeeds, but it settles on pandas 2.3.3 and numpy 2.x.

## Actionable notes
1. Removing the numpy pin entirely loses reproducibility and resolves numpy 2.x. numpy 2 removes aliases still used in older code (np.float_, np.NaN, np.alltrue, np.product, np.unicode_). Recommend an explicit bounded pin (e.g. numpy>=1.26,<2.3) or a grep for removed aliases before merge.
2. pandas>=2.0.0,<3.0 resolves to 2.3.3, not the previously pinned 2.1.4 - a behavior change beyond the bug fix. Consider tightening to the tested 2.1.x line if 2.3 is untested.
3. Cosmetic: blank line left where the numpy pin was.
4. Review-only note: no fix made by the reviewer, no merge taken.