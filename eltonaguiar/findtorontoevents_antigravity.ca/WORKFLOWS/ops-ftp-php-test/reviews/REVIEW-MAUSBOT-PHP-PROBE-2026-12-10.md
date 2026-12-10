# Ops FTP PHP test: output and safety review

Reviewed: 2026-12-10 UTC. Review-only documentation; no workflow changes made.

## Latest run metadata

- Workflow: `ops-ftp-php-test.yml`; GitHub reports it active and manually dispatched.
- Latest completed run: [45883470956](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/45883470956), 2026-11-26 19:24:54 UTC, `success`, `main`, commit `e8f591e3d475730f6511439ef8f4771de9074499`.
- Job [140128273653](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/45883470956/job/140128273653) ran for approximately four seconds. The previous run, 45883235226, also reported success.
- Source examined: [main at 2801363c88daf48dab1c1560d9395d727487cdf8](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/2801363c88daf48dab1c1560d9395d727487cdf8/.github/workflows/ops-ftp-php-test.yml). The corpus snapshot matches the relevant code.

## Verdict: successful diagnostic, but unsafe to treat green as a passing PHP test

The latest run's actual output reported HTTP 200 for the text probe and HTTP 404 for the PHP probe, followed by `cleanup-done`. The 404 is the diagnostic result the probe was designed to investigate, not proof the workflow itself malfunctioned. However, the green status only indicates that the shell completed: [lines 25-26, 43-49 and 61-62](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/2801363c88daf48dab1c1560d9395d727487cdf8/.github/workflows/ops-ftp-php-test.yml#L25-L62) disable exit-on-error and do not enforce FTP, HTTP, or cleanup success. The prior GREEN_VERIFIED conclusion should not be read as proof PHP was served or cleanup succeeded.

The workflow writes and removes fixed production names, including `_db_export_tmp.php`, without checking whether they already exist ([lines 28-29, 35-40, 55-58](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/2801363c88daf48dab1c1560d9395d727487cdf8/.github/workflows/ops-ftp-php-test.yml#L28-L58)). A dispatch could overwrite or delete another process's file. Actual concurrent use or damage is not established.

Both FTP command scripts contain expanded credentials at fixed `/tmp` paths and are not removed in the workflow; effective permissions and actual exposure were not verified ([lines 30-35, 51-55](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/2801363c88daf48dab1c1560d9395d727487cdf8/.github/workflows/ops-ftp-php-test.yml#L30-L55)). Certificate verification is disabled for both transfers. This confirms and extends the existing corpus safety note.

## Redacted log excerpt

Numbers are line numbers in `gh run view 45883470956 --log`; these are selected output lines, not the echoed shell script. Response body content is omitted.

```text
58  2026-11-26T19:24:57.3637655Z --- upload ---
61  2026-11-26T19:24:58.2084805Z --- fetch ---
62  2026-11-26T19:24:58.2689215Z HTTP 200  /zz_probe2.txt
63  2026-11-26T19:24:58.3447887Z HTTP 404  /_db_export_tmp.php
64  2026-11-26T19:24:58.3450046Z --- cleanup ---
65  2026-11-26T19:24:58.6695215Z cleanup-done
```

## Recommended action

Disable this one-off probe if no longer needed. If retained, use unique non-production probe names, protect and remove temporary credential files with a cleanup trap, verify the server certificate, and explicitly report and check upload, HTTP and deletion outcomes. Preserve diagnostic distinctions between an expected PHP 404 and infrastructure failure. Avoid overwriting or deleting an existing export.
