# FTP docroot probe review - 2026-12-10

Verdict: **SILENT_FAILURE**. Review only; no workflow fix or production operation was performed.

## Latest run and evidence

- Workflow: `.github/workflows/ops-ftp-docroot-probe.yml`, active, manual dispatch; self-hosted gx10, ten-minute timeout.
- Latest run: [45793728964](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/45793728964), source host, commit `551d9f2b7ab9c7940ab2dae07f5f4aa57d160beb`; started 2026-11-26 09:37:40 UTC, completed 09:37:58 UTC, GitHub conclusion `success`. Job `139818941963` and its probe step both report success.
- Redacted excerpt from `gh run view 45793728964 --log`, one-based lines, read 2026-12-10:
  - L51: `kind=source  host_set=yes  user_set=yes  pass_set=yes`
  - L68: `ls: ls -la: Login failed: 530 Login authentication failed`
  - L69: `cd: Login failed: 530 Login authentication failed`
  - L70: `--- inside /findtorontoevents.ca ---`
  - L72: `ls: ls -la: Login failed: 530 Login authentication failed`

The green result did not establish the FTP layout. The prior 2026-12-09 review's statement that there was no failure marker is contradicted by this run. The file's final pipeline runs `lftp ... | sed ... | head -60` (workflow line 60); without reliable propagation and handling of lftp command failures, the last filter can conceal an upstream failure. Even the directory heading is printed after the failed `cd`.

## Additional risks and fixes

- Lines 42-47 write expanded FTP credentials to a predictable `/tmp/probe.script` on a self-hosted runner; no cleanup is present. Exposure or persistence on the runner has not been verified. Use a securely permissioned unique temporary file, an EXIT cleanup trap, and avoid logging credentials.
- Line 44 disables certificate verification for a credential-bearing FTP connection; configure a trusted certificate or CA and verify the host instead.
- Fail the job on authentication, `cd`, and listing failures. Configure and test lftp failure behavior, preserve its exit status through logging, and emit the directory heading only after `cd` succeeds. Test successful and rejected credentials; do not rely on the pipeline's last filter as the verdict.
- This manual, short diagnostic has no dependency-install or cache step; cache optimization is not applicable.

The existing tracker verdict and metadata were not overwritten. This review supersedes their green interpretation for the cited run.
