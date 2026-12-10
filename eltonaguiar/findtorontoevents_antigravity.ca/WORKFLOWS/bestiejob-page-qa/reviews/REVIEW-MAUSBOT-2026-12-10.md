# BESTIEJOB page QA - review, 2026-12-10

Review only; no workflow change or merge.

## Verdict

Active workflow; latest overall runs failed before producing jobs. Their workflow
files contain unresolved merge-conflict markers, which is a plausible cause of
the failures, but GitHub supplied no job logs to confirm the diagnostic. Both
failed runs were on non-main branches. The last observed main run passed eight
tests on 2026-12-08; no newer main run verifies the current definition. The
older GREEN_VERIFIED metadata is stale for the latest runs.

## Run metadata and evidence

| Run | Event / branch | Created UTC | Conclusion | Jobs |
| --- | --- | --- | --- | --- |
| [48284862390](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48284862390) | push / fix/forward-trackers-20261209 | 2026-12-09 10:48:10 | failure | 0 |
| [48266516563](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48266516563) | push / fix/ml-retrain-requirements-pin | 2026-12-09 09:01:36 | failure | 0 |
| [48164839235](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48164839235) | push / main | 2026-12-08 21:24:31 | success | 1 |

Both failed run job APIs returned `total_count: 0`; `gh run view --log-failed`
returned `log not found` for each. The failed revisions contain conflict
markers at lines 31-42:
[48284862390 revision](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/73ce5df93dc496d6691258f564bfec7488729149/.github/workflows/bestiejob-page-qa.yml#L31-L42),
[48266516563 revision](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/ce4e7c97e5f77dd1ffd4bc29b01e3d07c97ba725/.github/workflows/bestiejob-page-qa.yml#L31-L42).
The [current main definition](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/4ba4e33c314e290f086bcee42de8b6e81edf0566/.github/workflows/bestiejob-page-qa.yml#L26-L52)
does not contain those markers.

Permitted log excerpt from `gh run view 48164839235 --log`, numbered in that
command's output (job 147826788346):

```text
251 Using system Chrome
260 Running 8 tests using 1 worker
287 8 passed (3.6s)
```

The workflow installs Playwright with `npm install --no-save` and uses system
Chrome when available (current definition lines 35-50). No explicit dependency
cache is configured; the successful run took about 48 seconds, so caching is
not established as an actionable bottleneck.

## Action

Resolve the conflict markers on the affected branches if still present, add or
enforce a workflow syntax/conflict-marker check before merge, and verify a new
main run against actual test output. Do not infer the failed runs' exact GitHub
diagnostic without an available annotation or log. Update stale corpus verdict
and latest-run metadata when the shared metadata owner reconciles this review.
