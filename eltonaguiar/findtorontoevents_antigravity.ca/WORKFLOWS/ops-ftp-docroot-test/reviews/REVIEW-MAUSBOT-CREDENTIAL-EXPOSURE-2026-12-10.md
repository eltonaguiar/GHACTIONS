# Ops FTP docroot test review — 2026-12-10

**Verdict: credential exposure and unreliable success; review only.**

The latest and only listed run was [45883005741, attempt 1](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/45883005741), dispatched on main at 2026-11-26 19:21 UTC, commit `421a61a8ca9511f9cbe3cc021f7093219091c685`. Job `140126721478` completed successfully in approximately four seconds. The workflow is still active and dispatch-only. The workflow blob at that commit matches the current default-branch blob `fbb290ffc6e28c327e648729c6739d729b5a2f2a`.

The numbered lines below refer to the 75-line job log, not echoed source lines. The log contains credential-bearing FTP URLs: their values are intentionally omitted here.

- Lines 64 and 67 contain FTP URLs with a password-like value not fully masked by GitHub. The public GHACTIONS evidence copy also contained the same exposure. Treat the FTP credential as compromised: rotate it and revoke the old one; restrict or remove exposed run logs and purge the evidence repository's history through the appropriate owner-supported process. Redacting the current evidence file alone does not remove history or the original Actions log.
- Lines 62, 70–72 show the expected probe body returned HTTP 200 at the root URL, while the `/public_html/` URL returned 404. This establishes what that particular run observed, not whether future probes succeed.
- Lines 73–74 only say cleanup was issued; they do not prove both remote files were deleted. The workflow writes a fixed probe filename to production and an interrupted run may leave it there.
- [Workflow lines 26–27 and 44–66](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/421a61a8ca9511f9cbe3cc021f7093219091c685/.github/workflows/ops-ftp-docroot-test.yml#L26-L66) disable shell failure handling, pipe FTP output through filters, print HTTP results without assertions, and end with an unconditional echo. Upload, HTTP, or cleanup failures can therefore still yield success. Existing evidence describing the result as verified solely because there were no failure markers is insufficient.
- Lines 32–43 and 55–66 generate fixed-name scripts containing expanded credentials under `/tmp` on a self-hosted runner; they are not removed by this workflow. The `pwd` output and disabled TLS certificate verification compound the risk.

**Recommended remediation:** rotate the exposed credential first and handle exposed logs and history; avoid credential-bearing URLs in output, use secure temporary files with restrictive permissions and guaranteed cleanup, verify TLS, capture FTP and HTTP errors explicitly, compare the expected probe body, and verify remote deletion. Consider disabling the one-off workflow once its owner confirms it is no longer needed.

No workflow fix or new dispatch was performed. No raw credential-bearing log is reproduced in this review.
