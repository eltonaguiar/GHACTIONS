# Dependency Graph review — 2026-12-10

**Verdict:** GitHub-managed workflow; latest sampled run completed and submitted
the direct dependencies, but the submitted snapshot does not contain resolved
versions or transitive dependencies. Treat it as partial inventory, not proof
that all installed dependencies are covered.

## Latest run and scope

- Repository: `eltonaguiar/findtorontoevents_antigravity.ca`
- Workflow: `Dependency Graph`, ID `281964861`,
  `dynamic/dependabot/update-graph` (active; no repository-owned YAML).
- [Run 48430553597, attempt 1](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48430553597):
  dynamic event on main, success, created 2026-12-09 23:26:59 UTC and updated
  23:28:33 UTC; run head SHA `77869c21bcf8a29080964348b36e6877fbff9030`.
- Job `update-pip-graph`, ID `148755702992`, ran 23:27:03–23:28:32 UTC.
  The submission itself names base SHA `98f58e9988d6772d17860c4db7a250840f462614`
  (job log lines 114, 140), different from the run head. Compare the
  snapshot with that base, not the run head.

## Evidence and assessment

Line numbers below refer to the raw log for job `148755702992` of the linked
run, attempt 1. Only short, non-secret excerpts are reproduced.

- Lines 137–166 show a `Dependency submission payload` for
  `ml_battleground/requirements.txt`, including `pkg:pypi/numpy` as a direct
  dependency. Lines 167–227 show the remaining direct package entries.
  The eleven names match the
  [manifest at the submission SHA](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/98f58e9988d6772d17860c4db7a250840f462614/ml_battleground/requirements.txt).
- The entries contain unversioned package URLs and empty `dependencies` arrays;
  lines 230–233 report `status: ok`. This shows a limited manifest-level
  snapshot, not resolved installed versions or a transitive dependency graph.
  The manifest also says torch is installed separately, so it is not represented
  by this particular requirements file. No conclusion is made about other
  snapshots or the aggregate GitHub dependency graph.
- Lines 236–237 show `create_dependency_submission` receiving HTTP 204. That
  verifies submission acceptance, not independent downstream graph ingestion.
- Line 53 says `Failed to parse GITHUB_REGISTRIES_PROXY environment variable`;
  this run nevertheless emitted the payload and received 204. Its cause and
  effects on other registries are not established.
- Line 244 reports `0/7 calls cached (0%)`. This is a platform proxy statistic,
  not evidence that repository dependency caching is broken or worth tuning.
  The job took about 89 seconds; no repository-owned cache change is justified
  from this sample.

**Follow-up:** If version-level or transitive vulnerability coverage is required,
compare the aggregate dependency graph with a reproducible resolved environment
and consider a supported dependency-submission snapshot from that environment,
including separately installed torch. Verify the supported integration before
changing anything. This review makes no workflow or configuration fix.
