# PR 1986 review — 2026-12-10

Review only; no workflow or scanner fix was made.

## Finding: pip-key suppression is global

PR [#1986](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/1986)
merged at 10:59 UTC as `17b4f9c05913ab92aa452bf0fad3277f0fd1983b`.
The resulting [.gitleaks.toml, lines 44–50](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/17b4f9c05913ab92aa452bf0fad3277f0fd1983b/.gitleaks.toml#L44-L50)
adds a global secret-targeted allowlist matching `^pip-[a-z0-9][a-z0-9.-]*$`,
without a path or rule constraint. It is not limited to `actions/cache` or to
the reported harmless cache key. For example, the synthetic value
`pip-a1b2c3d4e5f6g7h8i9j0` matches the expression. A real credential with a
matching shape, if detected by a rule, would be suppressed anywhere this
config is used. This is a potential blind spot, not evidence that such a
credential exists or leaked.

The [scan workflow](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/17b4f9c05913ab92aa452bf0fad3277f0fd1983b/.github/workflows/secret-scan.yml#L59-L67)
uses this config for PR scanning; the scheduled scans use it too
([lines 104–125](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/17b4f9c05913ab92aa452bf0fad3277f0fd1983b/.github/workflows/secret-scan.yml#L104-L125)).
Use an exact-value, rule- and path-scoped suppression where supported, and
exercise both the harmless cache key and synthetic unrelated secrets in
real PR-diff and scheduled scans. Do not rely on an anchored line regex
without verifying it against this repository's git-diff scan, since PR
#1986 reports that an earlier line-targeted attempt failed.

## Current checks

The updated [PR #1962 scan, run 48531349006](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48531349006/job/149099276624),
succeeded. That verifies its scan outcome, not the absence of the blind spot.
The [proof PR #1987 scan, run 48531948916](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48531948916),
was still running when inspected. PR #1985 proposes a separate global
exact-value entry, but #1986's broader matching entry is already on main; adding
the exact entry alone does not remove that broader suppression.

The regex match was checked locally; a full Gitleaks negative-control run was
not performed.
