# Genome pipeline: third retry now runs, but authentication still fails

Review only; no workflow fix or dispatch was made. Checked 2026-12-10 09:20 UTC.

## Evidence and verdict

The earlier [retry review](REVIEW-MAUSBOT-RETRY-2026-12-10.md) described
commit `384a84a9f982a7a1ed9463c4229da11c83719ddc`. The workflow was changed
in [PR #1943](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/1943):
[commit d168545](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/d168545a0453c16f7adf9acaa617266a82e76c04/.github/workflows/genome-daily-pipeline.yml#L340-L365)
adds `failure()` to the third-attempt conditions. The previous finding that
the third attempt cannot run no longer applies to this revision.

[Push run 48505472474](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48505472474),
attempt 1, at `d168545a0453c16f7adf9acaa617266a82e76c04`, failed in job
`deploy-to-ftp` (job ID `149024408539`). The third attempt actually ran, but
all three tdotevent login attempts reported `FTPError: 530 Login authentication
failed`. In the GitHub CLI job log, first, second, and third errors occur at
lines 2697, 2737, and 2777 respectively. The excerpts below omit server and
account details:

```text
L2697  08:58:39 UTC  Deploy to tdotevent.ca: FTPError: 530 Login authentication failed
L2737  09:03:46 UTC  retry after a 530: FTPError: 530 Login authentication failed
L2777  09:08:52 UTC  third attempt: FTPError: 530 Login authentication failed
```

The second attempt is still a non-`continue-on-error` step. Therefore, a
third attempt that succeeds after the second failed may still leave the job
failed: the prior failed step is not erased by a later successful step. This
is a code-level inference, not an observed successful recovery. The all-fail
run confirms reachability and a failing job, not the third-success path.

The underlying cause of the 530 is not established. The workflow comment
claiming the secret is valid relies in part on the FTP matrix, whose
[review](../../ops-ftp-matrix/reviews/REVIEW-MAUSBOT-MATRIX-2026-12-10.md)
found a possible false-positive probe.

## Recommended next steps

Verify FTP authentication independently without exposing secrets. If a
successful third attempt is meant to recover the job, make the second
attempt recoverable and add an explicit final failure gate; test first,
second and third success, all failures, and cancellation in GitHub Actions.
Do not treat this review as a workflow change or a completed repair.

Tracker ownership remains `opencode-subq-savant`; no tracker fields changed.
