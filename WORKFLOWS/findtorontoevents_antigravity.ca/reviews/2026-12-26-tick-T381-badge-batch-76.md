# Tick T381 - badge batch 76

Run time: 2026-12-26 03:12 EST (2026-12-26 08:12Z)
Scope: 8 workflow rows, alphabetical continuation after `ops-ftp-docroot-probe` (batch 75).
Verdicts: 1 GREEN_VERIFIED (finding), 2 SILENT_FAILURE, 5 BY_DESIGN (workflow disabled / no YAML on main).
Method: live `state` per workflow from `GET /repos/.../actions/workflows/<file>.yml`; run id resolved from each active workflow's own `gh run list --workflow <file> --branch main`; every log read with `gh run view <id> --log`; only timestamped runtime lines quoted (echoed `run:` blocks - the `^[[` caret-prefixed lines - rejected).

| workflow | run id | state | verdict |
|---|---|---|---|
| ops-ftp-docroot-test | - | disabled_manually | BY_DESIGN |
| ops-ftp-locate | 45795145735 | active | SILENT_FAILURE |
| ops-ftp-matrix | 48903581754 | active | SILENT_FAILURE |
| ops-ftp-names | - | disabled_manually | BY_DESIGN |
| ops-ftp-php-test | - | disabled_manually | BY_DESIGN |
| ops-htaccess-audit | 45884314421 | active | GREEN_VERIFIED (finding) |
| ops-laptop-ssh-setup | - | disabled_manually | BY_DESIGN (dark row) |
| ops-laptop-ssh-tunnel | - | disabled_manually | BY_DESIGN (dark row) |

## ops-ftp-docroot-test - no run - BY_DESIGN
- Live state this tick: `431997346  disabled_manually  Ops - FTP docroot test (write probe, delete probe)`; the YAML still exists on main (2589 B, `fbb290ffc6e2`). No new run can occur while disabled.
- History, not re-opened: its 2026-12-10 review found credential-bearing FTP URLs in the log (values omitted). That is the leaked-key class closed by the owner directive; this tick did not re-scan or re-open it.

## ops-ftp-locate - 45795145735 - SILENT_FAILURE
- Dispatch-only (`workflow_dispatch`), latest main run 2026-11-26 09:46, conclusion success - its main-branch run list holds exactly two runs, 45794320345 and 45795145735, both 2026-11-26. Self-hosted runner `gx10-arm64-linux-2` / `gx10-c9b9`.
- Runtime evidence (the probe did log in and list the docroot): `2026-11-26T09:46:56.1114978Z === pwd ===` followed by the ftp:// URL (its password is printed unmasked - value omitted here; the workflow's `sed` masks only the `open -u` line), `2026-11-26T09:46:56.1123097Z drwxr-xr-x  122 1001731297 vusers  259 Nov 26 08:44 findtorontoevents.ca`, `2026-11-26T09:46:56.1180201Z drwxr-xr-x    6 1001731297 vusers   94 Oct 12 04:20 MOVIESHOWS3`.
- Why not green: the `find` calls are malformed and the errors are swallowed by the success conclusion: `2026-11-26T09:46:57.9513856Z find: Access failed: 550 Can't change directory to /findtorontoevents.ca/3: No such file or directory` and `2026-11-26T09:46:57.9515064Z find: Access failed: 550 Can't change directory to /findtorontoevents.ca/-name: No such file or directory` (`-l 3 -name` were passed as lftp find *directories*). The step also ends on `2026-11-26T09:46:58.6089186Z sed: couldn't write 82 items to stdout: Broken pipe` (`| head -70`) with no `set -o pipefail`, so the last command's status is head's. This matches the existing REVIEW-EVIDENCE-2026-12-09 verdict (SILENT_FAILURE) - re-confirmed, not changed.

## ops-ftp-matrix - 48903581754 - SILENT_FAILURE (classification cannot fail)
- Dispatch-only, latest main run 2026-12-12 00:09, conclusion success, self-hosted `gx10-arm64-linux-3`. All four credential families and three cross pairs printed OK: `2026-12-12T00:09:21.2757860Z MAIN   (FTP_HOST/USER/PASS)        OK    login works   host=*** ip=162.210.101.60`, `2026-12-12T00:09:21.3645918Z 50WEBS (SERVER/USERNAME/PASS)      OK    login works   host=*** ip=162.210.101.60`, `2026-12-12T00:09:21.4614046Z TDOTEVENT (SERVER/USER/PASS)       OK    login works   host=*** ip=162.210.101.60`, `2026-12-12T00:09:21.5184711Z GODADDY (HOST_TE/USER/PASS)        OK    login works   host=*** ip=132.148.176.163`.
- Why not green: the OK line is the *else* branch of three text greps over captured lftp output - there is no exit-status check and `set +e` is set, so any failure whose text does not match `Login failed|530|authentication`, `not known|resolve`, or `timed out|timeout|refused` prints "OK login works". The existing REVIEW-MAUSBOT-MATRIX-2026-12-10 tested the executed shell body with a synthetic lftp and got OK on failure. A green run therefore proves lftp ran, not that it authenticated.
- Other observations from the same run: identity check `2026-12-12T00:09:21.6382168Z identity  user_TE_eq_50=yes pass_TE_eq_50=no host_TE_eq_50=yes host_TE_eq_MAIN=yes` - so TDOTEVENT and 50WEBS share user and host but not password, which does NOT support the workflow's own comment that a byte-identical pair would explain a 530 concurrency failure; `2026-12-12T00:09:21.6379534Z GODADDY creds  user_len=22 has_at=yes ...` (GoDaddy user is email-shaped). The GoDaddy host resolved and was reported reachable over FTP on 2026-12-12 - context for #2741 (GoDaddy 132.148.176.163 unreachable on 21/80/443/22), which would be a later outage, not a permanent one.

## ops-ftp-names - no run - BY_DESIGN
- Live state: `432002908  disabled_manually  Ops - filename block test (write probes, delete probes)`; YAML on main 4506 B. Its 2026-12-10 review (ACTION_REQUIRED: production write/delete probe, unchecked upload/request/cleanup status) is history; while disabled it cannot run, so nothing new is owed from this row.

## ops-ftp-php-test - no run - BY_DESIGN
- Live state: `431998597  disabled_manually  Ops - FTP php-serve test (write probe, delete probe)`; YAML on main 4002 B. Prior review stands (text probe 200, PHP probe 404, `cleanup-done` unconditional).

## ops-htaccess-audit - 45884314421 - GREEN_VERIFIED (finding)
- Dispatch-only, latest main run 2026-11-26 19:31, conclusion success. Runtime evidence: `2026-11-26T19:31:52.4704240Z FIND_TORONTO: downloaded 2866 bytes`; `2026-11-26T19:31:54.6552191Z TORONTOEVENT_DOTNET: NO .htaccess FOUND in /public_html`; `2026-11-26T19:31:57.2218838Z TORONTOEVENT_DOTNET_ROOT: downloaded 2866 bytes`; per-file parse `2026-11-26T19:31:57.2403415Z   size=2866B lines=73 crlf_double=False`, `2026-11-26T19:31:57.2403852Z   REWRITE: 16`, `2026-11-26T19:31:57.2404736Z   REDIRECT: 14` (identical for the GoDaddy root copy).
- Real side effect: remote .htaccess bytes were fetched and parsed, and the rules are protective - e.g. `RewriteRule (^|/)\.git(/|$) - [F,L]`, `RedirectMatch 404 (?i)/[.]env([.].*)?$`, `RedirectMatch 404 (?i)[.](sql|sql[.]gz|dump|tgz)$`, `RedirectMatch 404 (?i)/[.](htaccess|htpasswd|netrc|my[.]cnf)$`. No DENY, REQUIRE, SUSPICIOUS or UA_SNIFF section appeared at all (the counts dict held only REWRITE and REDIRECT).
- Findings, not failures: (1) `lftp ... >/dev/null 2>&1` with no status check means "NO .htaccess FOUND in /public_html" is indistinguishable from a failed login/cd - the absent-vs-failed ambiguity the 2026-12-10 review raised; (2) the GoDaddy root copy is byte-size and line-count identical to the 50webs copy (2866 B / 73 lines), which is either a genuine mirror or the same file read twice - this log cannot tell which; (3) no run since 2026-11-26, so the evidence is a month old.

## ops-laptop-ssh-setup - no run - BY_DESIGN (dark row)
- Live: `431323891  disabled_manually  Ops - laptop SSH setup`, but `GET contents/.github/workflows/ops-laptop-ssh-setup.yml` on main is `404 Not Found` - no YAML, no last completed run. There is no job code on the default branch to review; the row exists so the corpus reconciles with the actions API.

## ops-laptop-ssh-tunnel - no run - BY_DESIGN (dark row)
- Live: `431343689  disabled_manually  Ops - laptop sshd in WSL + reverse tunnel`; contents API `404 Not Found` on main; no last completed run. Same classification as its sibling.

## Not done
No merge, no PR comment, no workflow change, no new issue, no meta.json verdict promotion. Open queue refreshed this tick (not acted on): 1 open PR #2796 ("fix(audit-dashboard): repair a count-mismatch hybrid too, not only duplicate row", MERGEABLE) and 3 open issues #2795 (CI failure digest), #2757 (fast-path credential rotation due), #2741 (torontoevent.net GoDaddy unreachable) - the queue list in the work order is stale against this. Next tick continues after `ops-laptop-ssh-tunnel` (`ops-laptop-wsl-addkey`).
