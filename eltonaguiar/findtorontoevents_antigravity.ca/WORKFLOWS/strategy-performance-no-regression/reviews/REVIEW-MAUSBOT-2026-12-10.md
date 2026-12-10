# Strategy performance no-regression guard review — 2026-12-10

**Verdict: INEFFECTIVE / UNVERIFIED.** This is a review, not a workflow fix.

At main commit `638f732d4c479c5b60f60a0c2823d071880e3262`, the
[workflow](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/638f732d4c479c5b60f60a0c2823d071880e3262/.github/workflows/strategy-performance-no-regression.yml#L25-L28)
only runs on PR changes to `alpha_engine/data/strategy_performance.json`.
That path is [ignored](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/638f732d4c479c5b60f60a0c2823d071880e3262/.gitignore#L684)
and absent from the main Git tree. Normal writes to that untracked file do not
trigger the PR guard; a forced addition could. The existing `GREEN_VERIFIED`
metadata and sheet verdict therefore do not establish protection.

The [producer](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/638f732d4c479c5b60f60a0c2823d071880e3262/alpha_engine/forward_validator.py#L1048-L1103)
already attempts to preserve entries through a merge write and a manual-merge
fallback. This source inspection does not prove its runtime behavior or that
all writers use it. Audit all writers and exercise coverage-preservation and
error cases at write time; do not assume merely broadening the PR trigger can
compare the ignored runtime file.

## Run evidence

- Latest: [48284557385](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48284557385),
  push to `fix/forward-trackers-20261209`, failure at 2026-12-09 10:46 UTC,
  commit `73ce5df93dc496d6691258f564bfec7488729149`; no jobs or logs available.
  Its [workflow definition](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/73ce5df93dc496d6691258f564bfec7488729149/.github/workflows/strategy-performance-no-regression.yml#L30-L53)
  contains unresolved conflict markers. This explains why the YAML is invalid,
  but the missing run diagnostic prevents asserting GitHub's exact failure cause.
- [48265950286](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48265950286),
  push to `fix/ml-retrain-requirements-pin`, failure at 08:58 UTC, commit
  `ce4e7c97e5f77dd1ffd4bc29b01e3d07c97ba725`; no jobs or logs available, and
  the [definition](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/ce4e7c97e5f77dd1ffd4bc29b01e3d07c97ba725/.github/workflows/strategy-performance-no-regression.yml#L30-L53)
  likewise contains conflict markers.
- [26535883689](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/26535883689),
  PR run from 2026-05-27, reports success; its log is expired (HTTP 410), so
  the checked data and result cannot be independently established.

No run log was saved because none was available. No cache or performance
conclusion can be drawn from the unavailable logs. Current workflow checkout
uses full history with partial clone; whether a narrower fetch is safe would
require demonstrating base-SHA availability for PR comparisons.
