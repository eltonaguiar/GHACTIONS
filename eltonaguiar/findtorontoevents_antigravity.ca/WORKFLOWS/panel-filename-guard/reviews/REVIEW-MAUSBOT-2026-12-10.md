# panel-filename-guard review - 2026-12-10

**Verdict: NEEDS_ACTION.** The latest run did work and passed, but the guard
can silently miss equivalent Python code and unreadable files. This is a
review-only record; no workflow or guard fix was made.

## Latest run and evidence

- [Run 48458158216](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48458158216),
  run 696, push to main, commit `4dfbbaba69e09e2cdf939f734e236b20df39f58b`,
  created 2026-12-10 02:38:54 UTC, completed 02:39:56 UTC: success.
- Selected redacted `gh run view --log` lines (line numbers refer to the
  combined CLI log for this run, not source-file line numbers):
  - 231-242: the scanner reported its exemptions.
  - 244: `OK: no tool builds a sanitised panel filename outside the allowlist.`
  - 276: `9 passed, 2 warnings in 8.34s`.
- [Workflow at run commit](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/4dfbbaba69e09e2cdf939f734e236b20df39f58b/.github/workflows/panel-filename-guard.yml#L34-L48)
  checks the repository and then runs its tests. It has no pip cache; pytest is
  installed afresh, so caching is a possible minor optimisation, not an
  evidenced correctness failure. Run duration above includes checkout.

## Findings and fixes

1. **Equivalent syntax escapes detection.** The
   [sanitisation expression](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/4dfbbaba69e09e2cdf939f734e236b20df39f58b/tools/check_panel_filename_resolution.py#L40-L43)
   requires `replace(` with no intervening whitespace. Valid Python
   `p = CACHE / ("%s_1d.csv" % sym.replace ("=", "_"))` constructs the
   same short filename but does not match that expression. Python's parser
   accepts the example and a direct test of the exact regex matched the
   filename but not the sanitiser; the no-space equivalent matched both.
   The [existing tests](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/4dfbbaba69e09e2cdf939f734e236b20df39f58b/tests/test_panel_filename_guard.py#L23-L30)
   cover only the no-space forms. Use AST-based recognition or handle valid
   whitespace explicitly, with a regression test for the example and other
   equivalent forms.

2. **Read errors can produce a false green.**
   [scan_file](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/4dfbbaba69e09e2cdf939f734e236b20df39f58b/tools/check_panel_filename_resolution.py#L103-L115)
   returns an empty hit list on `OSError`, while
   [the final result](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/4dfbbaba69e09e2cdf939f734e236b20df39f58b/tools/check_panel_filename_resolution.py#L156-L179)
   reports success if no violations were collected. `os.walk` also has no
   error callback. Fail with a diagnostic on traversal or file-read errors and
   test that an inaccessible file or directory cannot pass as clean.

The successful run proves the existing implementation ran, not that every
semantically equivalent filename construction or every unreadable path is
covered. No claim is made that either gap occurred in that run.
