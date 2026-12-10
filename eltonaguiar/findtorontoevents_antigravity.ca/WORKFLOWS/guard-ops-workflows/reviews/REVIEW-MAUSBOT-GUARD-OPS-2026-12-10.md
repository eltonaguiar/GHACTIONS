# guard-ops-workflows: evidence review, 2026-12-10

**Verdict: NEEDS_ACTION.** The last main-branch run inspected a clean range, but
its green result does not establish that the gate fails safely when inspection
is impossible. This is a review, not a workflow fix.

## Latest run metadata

GitHub API queried 2026-12-10 UTC:

| Run | Event / branch | Created UTC | Conclusion | Jobs |
|---|---|---|---|---|
| [48284821438](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48284821438) | push / fix/forward-trackers-20261209 | 2026-12-09 10:47:56 | failure | 0 |
| [48266139007](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48266139007) | push / fix/ml-retrain-requirements-pin | 2026-12-09 08:59:24 | failure | 0 |
| [46935675646](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/46935675646) | push / main | 2026-12-02 18:06:53 | success | 1 |

Both newer failures have no jobs or check-run annotations via the API, and
GitHub returned "log not found". Their causes are unknown; neither is evidence
of a failing main-branch execution. The existing metadata cites only the
December 2 run and its `GREEN_VERIFIED` verdict is too broad.

## Actual output and limitations

Redacted excerpts from `gh run view 46935675646 --log`, line-numbered in the
returned combined log (job 143656588186):

```text
235-237  incident-dependent tests, including test_incident_range_is_a_violation: skipped (commit absent in clone)
238      test_unreadable_range_warns_instead_of_failing ... ok
282      range: 8169511ee29a733bbc9f560a5f4f63d6634fbd38..51e7f9f06ef348c3632d2664f20389cddcd0a64b
283-284  both endpoint commits available
296      ok: no protected workflow deleted in that range
```

The endpoint fetch took about 140 seconds (lines 282-283) of the 150-second
run; it is a performance concern, not proof of a recurring timeout.

At source revision
[`2da981be`](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/2da981be65db9ee839825b226dcd5ea7d2077725/tools/guard_ops_workflows.py#L124-L130),
a git inspection error returns exit code 0 with a warning. The
[workflow](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/2da981be65db9ee839825b226dcd5ea7d2077725/.github/workflows/guard-ops-workflows.yml#L75-L102)
can continue when an endpoint is unavailable. Thus an uninspectable range may
show success without checking for deletion. This is a code-path finding, not a
claim that the successful run had an uninspectable range.

The workflow also checks out and fetches endpoints at depth 1, while
[`git log before..after`](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/2da981be65db9ee839825b226dcd5ea7d2077725/tools/guard_ops_workflows.py#L94-L104)
is used to identify automated commits. Endpoint availability alone does not
prove that intermediate history is complete; investigate multi-commit pushes
with a shallow-clone test before relying on that classification.

## Actionable follow-up

1. Make an uninspectable non-dry-run range fail explicitly; keep replay-mode
   behavior intentional and covered by tests.
2. Test with a synthetic protected deletion and with multi-commit shallow
   history, rather than relying on an old incident commit available in the
   checkout. Fetch enough history to establish the complete range.
3. Investigate the two jobless branch failures separately. Recheck a current
   main run after any fix; do not infer its health from the older green run.
