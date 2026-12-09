# quant-auditor-fast-pr review — 2026-12-09

**Verdict: INSUFFICIENT_DATA / misleading green, by explicit fallback design.**
The two latest completed PR runs succeeded without running the quant auditor.
The schema checks did run; they are not a quant audit. The existing
GREEN_VERIFIED review does not establish that the agent actually ran.

## Latest run metadata

- [Run 48355845792](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48355845792), attempt 1: success, pull_request, branch `rebuild-pr-1649-symbols`, head `c9172942cfd7facb4fa186606cbd466708a4328f`, created 2026-12-09 16:58:48 UTC, updated 16:59:34 UTC.
- Job `audit` 148488718348: 16:58:50–16:59:33 UTC; checkout 31 seconds, validator dependency installation 4 seconds. No pip cache is configured in the run's workflow.
- [Run 48347976373](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48347976373), also success on a PR, shows the same fallback.
- The later listed failed push run 48284211823 has zero jobs; it is not evidence that an audit job failed.

## Redacted log excerpts

Line numbers are from `gh run view <run> --log | nl -ba`, retrieved 2026-12-09; only the relevant non-secret lines are reproduced.

```text
48355845792:310  ##[notice]claude CLI not available in runner — skipping auditor invocation. Validation steps still ran.
48355845792:333  verdict: INSUFFICIENT_DATA | claims: 0 | warnings: 0
48355845792:398  ##[warning]quant-auditor-fast verdict: INSUFFICIENT_DATA — see comment
48347976373:307  ##[notice]claude CLI not available in runner — skipping auditor invocation. Validation steps still ran.
48347976373:330  verdict: INSUFFICIENT_DATA | claims: 0 | warnings: 0
48347976373:395  ##[warning]quant-auditor-fast verdict: INSUFFICIENT_DATA — see comment
```

At the [PR head revision](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/c9172942cfd7facb4fa186606cbd466708a4328f/.github/workflows/quant-auditor-fast-pr.yml#L78-L106), lines 80–82 explicitly allow a non-blocking fallback, lines 84–98 write a synthetic INSUFFICIENT_DATA result and exit successfully, and lines 162–171 only warn on that verdict. This conflicts with the file header at lines 7–9, which says INSUFFICIENT_DATA fails the check. The fallback also asserts `dashboard_data_ok: true` without the auditor running. PR commenting uses `check=False` at line 157, so a failed comment is not enforced as a job failure.

## Actionable follow-up

Decide whether this is an optional informational check or an enforcement gate. For a gate, provision and authenticate a supported runner, fail explicitly on missing/failed invocation and INSUFFICIENT_DATA, and test the missing-runner, timeout and REJECT paths. If intentionally optional, rename or clearly label the check as skipped/not audited and correct the contradictory header; avoid reporting synthetic dashboard validation as performed. Surface a failed PR-comment delivery. Consider caching the small validator install only after measuring benefit; checkout dominates this run.

This is review-only documentation; no workflow change was made.
