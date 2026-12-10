# Runner Smoke Test (Linux) review — 2026-12-10

Review only; no workflow or runner changes.

## Verdict: informational probe, not a readiness gate

The latest run is green although it reports a missing package. This is
consistent with the workflow's stated purpose as an on-demand capability
probe; it does not by itself establish that the runner is ready for jobs
requiring every listed package. The prior evidence review already identified
the missing package. The tracker label `GREEN_VERIFIED` should not be read as
an assertion that all capabilities passed.

## Latest run and redacted evidence

- [Run 45907858271](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/45907858271),
  job 140208835533: `workflow_dispatch`, main at
  `1ebee1e48423d219412ced1a9051c37adad85341`, started
  2026-11-26 22:56:06 UTC, completed 22:56:13 UTC, conclusion `success`.
  This is historical output, not proof of the runner's present state.
- Redacted excerpt of `gh run view 45907858271 --log`, numbered in output
  order (line numbers are for that rendering, not GitHub source lines):

  ```text
  73  2026-11-26T22:56:10.5510346Z   lightgbm   MISSING (ModuleNotFoundError)
  77  2026-11-26T22:56:10.6499484Z passwordless sudo: NO
  86  2026-11-26T22:56:10.9499342Z github.com: 200
  87  2026-11-26T22:56:11.3240672Z pypi.org: 200
  ```

- [Executed workflow, lines 23–56](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/1ebee1e48423d219412ced1a9051c37adad85341/.github/workflows/runner-smoke-test-linux.yml#L23-L56):
  `set +e`, caught import exceptions, and fallback messages deliberately
  continue the probe. The two `curl` commands do not use `--fail`, so HTTP
  error responses can also leave the step successful. The observed HTTP
  statuses in this run were both 200; no HTTP error was observed here.
- No dependency installation or caching occurs in this probe; the latest
  job ran for roughly three seconds, with no material performance issue
  evident from this sample.

## Action

Keep the probe informational if that is the intended contract, but label its
success accordingly and inspect its output. If it is meant to gate readiness,
define the required tools and packages per runner label, aggregate failed
checks into a nonzero exit, and explicitly validate acceptable HTTP status
codes. Confirm with a fresh dispatch rather than assuming this older snapshot
describes current runner capabilities.
