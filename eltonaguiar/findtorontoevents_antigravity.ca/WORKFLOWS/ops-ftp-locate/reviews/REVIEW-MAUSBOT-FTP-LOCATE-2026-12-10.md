# FTP docroot locator: status and temporary credential handling

Review only; no workflow changes or new run were made.

## Verdict

The active, manually dispatched workflow can report success when its FTP
probe fails. Its self-hosted runner also writes expanded FTP credentials into
the fixed file `/tmp/l.script` without an explicit restrictive permission or
cleanup. The file may persist after the job; actual exposure has not been
verified. Certificate verification is disabled.

## Run and evidence

- Latest run checked 2026-12-10: [45795145735](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/45795145735), attempt 1, `workflow_dispatch`, created 2026-11-26 09:46:52 UTC, completed 09:50:41 UTC, conclusion `success`, head `0b41c4f0d93cc06c627988a869aad14a6718765a`. Job `139823783978` and its `Locate docroot` step concluded `success`.
- Redacted log excerpt, line numbers from `gh run view 45795145735 --log | nl -ba`:
  - 103: `find: Access failed: 550 Can't change directory to /findtorontoevents.ca/3: No such file or directory`
  - 104: `find: Access failed: 550 Can't change directory to /findtorontoevents.ca/-name: No such file or directory`
- The prior [evidence review](REVIEW-EVIDENCE-2026-12-09.md) already identified these `find` errors; they are not a new discovery. The tracker and metadata still call the workflow `GREEN_VERIFIED`.
- [Workflow at run commit](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/0b41c4f0d93cc06c627988a869aad14a6718765a/.github/workflows/ops-ftp-locate.yml#L20-L49) has the same Git blob (`bfcdc062932e750e5d0ef4cbbd224b257c7fdc85`) as main when checked. Lines 26 and 49 disable immediate exit and pipe the FTP client through `sed` and `head`; a local synthetic client exiting 73 produced pipeline status 0. This demonstrates the shell failure mode, not a new live FTP failure.
- Lines 21-24 and 27-32 expand the secret environment variables into `/tmp/l.script`; no removal or explicit file-mode restriction appears through the end of the workflow at line 49. Line 29 disables TLS certificate verification. Output redaction does not remove the file or protect its contents.

## Actionable fixes

Use a private `mktemp` file with restrictive permissions and an EXIT trap, or avoid a credential-bearing disk file; avoid fixed shared paths. Enable certificate validation with appropriate trust configuration. Capture and propagate the FTP client's exit status, use supported `lftp find` syntax, and explicitly validate that the expected directory was found. Verify cleanup and failure behavior with a controlled stub before a separately authorized live run. Reconcile the stale green tracker verdict with the existing silent-failure evidence.
