# Protected Path Guard review — 2026-12-10

Review only; no workflow changes were made. Verdict: **conditional green**:
the observed push was checked, but manual dispatch does not supply a comparison
range and a missing base is intentionally treated as a successful skip.

## Run evidence

[Run 48475419860](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48475419860)
was a successful main push at 04:53:57 UTC, head
`2f1b222dc253278720393e2a6df366fe057be63a`, updated 04:55:01 UTC.
At 04:56 UTC newer runs 48475775559 and 48475768712 were in progress.
The following selected, non-secret lines are from `gh run view 48475419860
--log`, numbered in that output:

```text
269 range: 222a054dd5d5eb4356b2758f52dad00c630ce707..2f1b222dc253278720393e2a6df366fe057be63a
315 merge base: 222a054dd5d5eb4356b2758f52dad00c630ce707 (base tip 222a054dd5d5eb4356b2758f52dad00c630ce707, head 2f1b222dc253278720393e2a6df366fe057be63a)
347 Ran 23 tests in 1.764s
378 PROTECTED PATH GUARD: clean -- no unexplained deletions under updates/, research/theory_lab/, docs/strategy_hub/
379 range measured from base 222a054dd5 is already the merge base with 2f1b222dc2
```

The [comparison](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/compare/222a054dd5d5eb4356b2758f52dad00c630ce707...2f1b222dc253278720393e2a6df366fe057be63a)
contains one commit and modifies `updates/2026-12-10-meme-scanner-db-credentials.md`
and one PHP file, with no protected deletion. This is a nonempty comparison.
Correction to the previous 2125Z review: base equalling merge-base does **not**
imply an empty range; emptiness depends on base equalling head.

## Actionable limitations

* [Workflow lines 47–48, 88–100, 184–185](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/2f1b222dc253278720393e2a6df366fe057be63a/.github/workflows/protected-path-guard.yml#L47-L48)
  enable manual dispatch, but use push `before` and `after` fields for every
  non-PR event. Those fields are absent on workflow_dispatch; the actual
  deletion-check step is skipped when base is empty. No manual run was found
  in the recent dispatch run listing; this is a code-derived risk, not an
  observed failed dispatch. Either require explicit base/head inputs for manual
  runs or disable dispatch, and ensure the result cannot be mistaken for a
  checked range.
* [Guard lines 210–213 and 295–297](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/2f1b222dc253278720393e2a6df366fe057be63a/tools/protected_path_guard.py#L210-L213)
  return success for missing or zero base. This is documented behavior for
  force-push/first-push cases, but a green result does not prove coverage when
  fetch fails; make the undecidable status visible and consider failing closed
  for nonzero missing bases or verifying via an alternate comparison source.

The workflow uses a shallow checkout, no dependency installation and no package
cache. In the observed run, resolving/fetching the base took about 30 seconds;
this is an observation, not evidence that caching would improve the guard.
