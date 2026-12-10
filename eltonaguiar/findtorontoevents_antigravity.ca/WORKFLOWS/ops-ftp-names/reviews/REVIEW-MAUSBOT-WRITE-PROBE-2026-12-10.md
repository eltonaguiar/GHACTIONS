# ops-ftp-names: review-only follow-up, 2026-12-10

**Verdict: ACTION_REQUIRED.** The active, dispatch-only workflow is a production
write/delete probe, not the read-only, inert probe described in the existing
metadata. No workflow fix was made in this review.

## Evidence

- [Current workflow, lines 25-59](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/092685d18d17158db3900a47c08ad7b0092a32e4/.github/workflows/ops-ftp-names.yml#L25-L59):
  it writes five PHP files to the production FTP directory, requests them, and
  attempts to delete them. The file at the latest run's commit matches this
  behavior.
- [Run 45883908583](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/45883908583),
  job 140129792550, 2026-11-26, reported success. Its log lines 56-60 show four
  HTTP 200 responses and one 404 for `_db_export_tmp.php`; line 61 says
  `cleanup-done`. The sanitized excerpt is saved alongside this review.
- `set +e`, the `lftp | mask | tail` pipelines, unchecked curl status and the
  unconditional final echo mean the job can succeed after upload, request or
  cleanup errors. The final message alone does **not** prove deletion; the
  recorded responses do not independently establish upload or deletion for
  every file.
- The generated `/tmp/u.script` and `/tmp/c.script` interpolate FTP credentials
  and have fixed names on a self-hosted runner; this workflow does not remove
  them. The code creates a risk of credentials persisting on that runner;
  actual persistence or access by others has not been verified. TLS
  certificate verification is disabled, as already noted in the existing
  metadata.

## Recommended fixes

Disable or retire the one-off workflow if no longer needed. If retained, use
isolated temporary files with restrictive permissions and guaranteed cleanup,
verify TLS certificates, use unique non-production probe names, explicitly
check each upload, response and deletion, and fail when verification fails.
Review existing runner temporary files and rotate credentials if exposure is
confirmed, following the owner's security process. Correct the metadata's
read-only description. This is a review, not a workflow change.
