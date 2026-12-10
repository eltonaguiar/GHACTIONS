# CI review - 2026-12-10

**Verdict:** conditional coverage gap; the reviewed push succeeded, but the
changed-Python style gate can report a skip when its comparison base is missing.
This is a review only; no workflow change was made.

## Latest run at review time

[Run 48472117289](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48472117289):
push to main, commit `454dc5248e168d9846ad882aa4ecd1def7b311a1`,
2026-12-10 04:27:43-04:28:54 UTC; success. Build job 148898673973 and
lint job 148898674280 both succeeded. Prior review:
`reviews/hermes-laptop-zerou_2026-12-09.md` (completed claim, not an active lease).

## Redacted log excerpts

Line numbers refer to the combined `gh run view --log` output for this run;
only relevant output is reproduced.

| Lines | Job output |
|---|---|
| 604-609 | Python pip cache hit and restored successfully; cache size approximately 139 MB. |
| 240, 632 | Build and lint each installed 103 npm packages (7s and 6s respectively). |
| 686 | JavaScript parsed: 163 files, 0 unexpected failures. |
| 777-781 | 6,321 Python files compiled, 0 syntax errors; 4 excluded, 1 symlink. |
| 323-329 | Four required pages had tags; 356 JSON payloads checked; BUILD OK. |
| 915-916 | No Python files changed; ruff style gate skipped, with base `c2d992a5bcab7d1326ecaf54359ce5cd16fdec1f`. |

The last skip is justified for this specific push: the
[commit](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/commit/454dc5248e168d9846ad882aa4ecd1def7b311a1)
changed a workflow and an updates document, not Python.

## Actionable gap

At the reviewed revision,
[`ci.yml` lines 266-308](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/454dc5248e168d9846ad882aa4ecd1def7b311a1/.github/workflows/ci.yml#L266-L308)
uses a shallow checkout. For manual dispatch or an unavailable push base,
`HEAD~1` may not exist and the fallback becomes `HEAD`, so the diff compares
HEAD with itself and claims no Python files changed. A failed `git diff` also
sets the file list empty and exits successfully after a warning and a misleading
no-files notice. Earlier successful manual
[run 47996491233](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/47996491233)
demonstrates the first path: its combined log lines 498-499 say the style gate
skipped with base equal to that run's head
`c3b0c8f6189e7be25ef9f609383c8c49bb149767`. That historical run does not
establish that a changed Python file was missed.

Fetch a valid parent or require an explicit comparison base; if unavailable or
the diff fails, fail the gate or explicitly run the relevant checks over the
whole tree instead of asserting no files changed. Add tests for manual dispatch,
an unavailable base and a failed diff. The separate whole-tree F821 and syntax
checks do not establish that the changed-file style gate ran.

## Performance and limits

The pip cache worked in this run. Both jobs independently run `npm ci`; the
build step shown at lines 349-417 of the workflow is Python-only. Evaluate
removing the build job's install after verifying npm lifecycle scripts are not
needed for the checked output. Checkout consumed approximately 20s in build
and 27s in lint, from job step metadata; no measured improvement is claimed.
The workflow explicitly says it does not run tests. This review did not execute
the failure paths or make a fix.
