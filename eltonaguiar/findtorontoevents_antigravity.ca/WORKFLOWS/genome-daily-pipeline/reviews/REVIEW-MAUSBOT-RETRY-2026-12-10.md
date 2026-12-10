# Genome pipeline: third FTP attempt is unreachable after a failed second attempt

**Update 2026-12-10:** This finding applied to the revision reviewed below.
PR #1943 changed the condition, and a later run reached the third attempt.
See the [follow-up](REVIEW-MAUSBOT-RETRY-FOLLOWUP-2026-12-10.md) for
current evidence and the remaining recovery concern.

Review only; no workflow fix or dispatch was made.

## Evidence and verdict

At main commit `384a84a9f982a7a1ed9463c4229da11c83719ddc`, the
[workflow](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/384a84a9f982a7a1ed9463c4229da11c83719ddc/.github/workflows/genome-daily-pipeline.yml#L321-L364)
allows the first tdotevent deploy to fail (lines 321-331), but its second
attempt is not `continue-on-error` (lines 340-350). The following pause and
third attempt test `steps.tdot_try2.outcome == 'failure'` (lines 352-364)
without a status-check function. GitHub Actions applies the default
`success()` condition to these `if` expressions, so a failed second
attempt causes both steps to be skipped. Thus the third attempt introduced by
[merged PR #1933](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/1933)
does not run in the failure case it is intended to handle.
[GitHub documents the implicit `success()` condition](https://docs.github.com/en/actions/reference/workflows-and-actions/expressions#status-check-functions).
This is a static finding; a post-merge failed second attempt has not yet been
observed.

The latest completed scheduled run when checked,
[48487406903](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48487406903),
failed on 2026-12-10 at the tdotevent retry with `FTPError: 530 Login
authentication failed` (retry log timestamp 07:30:39 UTC). It predates the
merge. The post-merge push run
[48499756358](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48499756358)
was still in progress at the check; its deploy outcome is not known.

The PR and older metadata also cite the FTP matrix's printed OK as proof that
the current credentials work. That conclusion is not established:
[the matrix review](https://github.com/eltonaguiar/GHACTIONS/blob/main/eltonaguiar/findtorontoevents_antigravity.ca/WORKFLOWS/ops-ftp-matrix/reviews/REVIEW-MAUSBOT-MATRIX-2026-12-10.md)
demonstrates that an unexpected nonzero client exit can be printed as OK.
The 530's underlying cause remains unverified; the prior successful deploy
does not establish that current credentials are valid.

## Recommended fix

Make the second attempt recoverable and gate the delay and third attempt on
its actual outcome, while ensuring a failed final attempt still fails the job.
Test first-attempt success, second-attempt success, third-attempt success, and
all-attempts-fail paths in GitHub Actions, and check cancellation behavior.
Separately verify authentication using a probe that checks the client exit
status and positive login evidence without exposing credentials.

Tracker ownership remains `opencode-subq-savant`, DONE; this note does not
change that claim or its tracker fields.
