# 2026-12-10T11:10Z — three dispatch-only workflows could write `.php` into the live docroot; disabled

## How they were found

Of **56 dispatch-only** corpus rows, **44** carry write capability (FTP/git/MySQL markers in their stored YAML). Filtering
to the ones that **upload** rather than merely connect leaves three:

| workflow | what it uploads | then |
|---|---|---|
| `ops-ftp-php-test` | `put /tmp/_db_export_tmp.php -o _db_export_tmp.php`, `put /tmp/zz_probe2.txt -o zz_probe2.txt` | `rm -f` both |
| `ops-ftp-names` | `put` five filenames including `_probe.php` and `_dbprobe.php` | `rm -f` all five |
| `ops-ftp-docroot-test` | `put /tmp/zz_docroot_probe.txt -o zz_docroot_probe.txt` | `rm -f` |

The other FTP probes - `ops-ftp-matrix`, `ops-ftp-locate`, `ops-ftp-docroot-probe` - and `db-credentials-test` contain no
`put`/`STOR`/`DELE` at all. They stay enabled; they are read-only and one of them (`ops-ftp-matrix`) is the tool that
separated "bad credential" from "bad host" in the genome 530 investigation.

## The harm, stated concretely

These are `.php` uploads, not text files: if a dispatched run is **cancelled or times out between `put` and `rm`**, an
executable file stays in a public docroot. That is a standing capability to write executable content to production,
triggerable by anyone with dispatch rights, and every one of these ran exactly once on **2026-11-26** to answer a question
that is now recorded.

## Action

`gh workflow disable` on all three, then re-read each: **`state=disabled_manually`** for all three (the API reported
`active` before). Reversible with `gh workflow enable`.

## The risk was latent, not realized

After disabling, every filename these probes write was requested at both hosts:

```
https://findtorontoevents.ca/{_probe.php,_dbprobe.php,_export_tmp.php,_db_export_tmp.php,db_export_tmp.php,zz_probe2.txt,zz_docroot_probe.txt}
https://findtorontoevents.ca/findstocks2_global/{same}
```

All 14 return **404**. No probe was stranded by a past interrupted run.

## Corpus

Each row: `verdict BY_DESIGN`, `kind/workflow_state disabled`, `final_state DISABLED_FEATURE_RESIDUAL`, with the reason and
the leftover check recorded in `verdict_note`.
