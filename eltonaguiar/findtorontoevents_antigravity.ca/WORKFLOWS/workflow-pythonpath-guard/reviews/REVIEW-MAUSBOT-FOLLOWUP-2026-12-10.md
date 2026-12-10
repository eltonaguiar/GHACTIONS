# Workflow PYTHONPATH Guard — follow-up review, 2026-12-10

**Verdict: false-success risk.** This is a review-only update; no workflow or
application code was changed. The previous GREEN_VERIFIED conclusion is too
broad: a successful run confirms that the guard ran, not that it detects every
broken invocation.

## Latest run evidence

- [Run 48454046171](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48454046171):
  push to main at `bcb14c955e73b596867d074918e4928aad9cad80`, created
  2026-12-10 02:08:13 UTC, completed successfully at 02:08:56 UTC.
- Redacted excerpt of `gh run view 48454046171 --log`, numbered in the order
  returned by that command:
  - L236-L237: `python tools/check_workflow_pythonpath.py`
  - L247: `repo-package-as-script guard: 644 invocation(s) checked, 0 violation(s)`
- [Workflow at that revision](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/bcb14c955e73b596867d074918e4928aad9cad80/.github/workflows/workflow-pythonpath-guard.yml#L13-L43)
  runs on relevant PRs and workflow-file pushes to main. It installs PyYAML
  on each invocation; setup overhead is larger than the scan, but no cache
  change is recommended for this single small dependency without measurement.

## Reproduced blind spot

[`_bootstrap_levels`](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/bcb14c955e73b596867d074918e4928aad9cad80/tools/check_workflow_pythonpath.py#L78-L109)
looks for a `sys.path` insertion anywhere in the script and counts `.parent`
strings anywhere in the text, including comments. Lines 119-124 then treat
that unrelated count as proof that the script adds the repository root.

An isolated fixture used a workflow step `python tasks/run.py`, a root package
`pkg`, and this script:

```python
import sys
sys.path.append("/not-the-repo-root")
# Unrelated example: Path(__file__).resolve().parent.parent
import pkg
```

With `PYTHONPATH` unset, the current checker reported `1 invocation(s)
checked, 0 violation(s)` and exited 0, while running the script from the
fixture root failed with `ModuleNotFoundError: No module named 'pkg'` and
exited 1. This demonstrates a detection gap; it does not establish that a
current production workflow has this exact defect.

**Fix:** associate path manipulation with the actual expression inserted
into `sys.path`, not unrelated source text or comments; conservatively flag
unproven bootstraps and add regression tests for unrelated insertions/comments.
Also surface YAML parse errors and missing-script counts rather than silently
ignoring them ([scanner lines 176-204](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/bcb14c955e73b596867d074918e4928aad9cad80/tools/check_workflow_pythonpath.py#L176-L204)).
