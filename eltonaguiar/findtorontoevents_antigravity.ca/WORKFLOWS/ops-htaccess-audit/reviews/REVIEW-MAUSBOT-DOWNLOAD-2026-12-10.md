# Ops htaccess audit: review 2026-12-10

**Verdict: inconclusive / false-success risk.** The dispatch-only workflow is
active, but its latest successful run does not prove that every remote file was
retrieved or that the reported profiles were current. This is a review only;
no workflow fix was made.

## Latest run and provenance

- [Run 45884314421](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/45884314421):
  workflow_dispatch on main, commit `2f65d214ee4bc45ecbd4d6deabc6f505a1a31d94`,
  2026-11-26 19:31:49–19:31:59 UTC, success; audit job `140131104716`
  succeeded. This was the latest run when checked on 2026-12-10.
- Current main `11bc4a7cc67f96cc9138ae8203a717cee8affbe5` and that run have
  the same workflow blob `4f83997c9c030c7daa25d6ed6ea01c3369b4414e`.
  The archived `meta.json` records a different blob, so use the pinned
  [actual source](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/2f65d214ee4bc45ecbd4d6deabc6f505a1a31d94/.github/workflows/ops-htaccess-audit.yml)
  rather than assuming the archived copy matches.
- Excerpts below are from `gh run view 45884314421 --log`, with 1-based line
  numbers in its combined output. Only non-secret output is reproduced.

## Findings

1. **A failed download can appear absent or stale.** The
   [source lines 30–49](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/2f65d214ee4bc45ecbd4d6deabc6f505a1a31d94/.github/workflows/ops-htaccess-audit.yml#L30-L49)
   disable error exit, discard `lftp` output and status, reuse fixed `/tmp`
   output paths, and infer success from whether a non-empty local file exists.
   The job is on a self-hosted runner. An FTP error can therefore be described
   as a missing file, or an earlier non-empty file can be profiled as if freshly
   downloaded. The actual run reported one location absent; the logs do not
   establish whether it was truly absent, whether FTP failed, or whether the
   other two outputs were fresh.

   ```text
   L96  FIND_TORONTO: downloaded 2866 bytes
   L97  TORONTOEVENT_DOTNET: NO .htaccess FOUND in /public_html
   L98  TORONTOEVENT_DOTNET_ROOT: downloaded 2866 bytes
   L132   absent (or empty) - no .htaccess at this location
   L135   size=2866B lines=73 crlf_double=False
   ```

2. **Secret-bearing temporary script and TLS verification.** The same source
   writes FTP login credentials to fixed `/tmp/g.script`, with no explicit
   permissions or cleanup, and disables certificate verification. The file may
   persist on the self-hosted runner and be readable depending on its umask and
   host permissions; no exposure is established by this review. The certificate
   verification issue was already flagged in the archived metadata.

## Recommended fix

Use a private `mktemp -d` directory with `umask 077` and a cleanup trap; create
fresh outputs, check each FTP exit status, report download failure separately
from an explicitly verified missing file, and fail or mark the audit incomplete
if a required source is unavailable. Verify server certificates. Add a test
where FTP fails while a stale prior file exists, and one for a genuine missing
file. Treat detection output as informational unless explicit failure criteria
are added. No dependency installation or cache optimization is relevant to this
single short audit run.
