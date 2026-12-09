# Two enabled FTP probes can write executable code into the production docroot

**Found 2026-12-09T22:15Z** while answering "is there harm in keeping non-scheduled workflows enabled?". These seven
came up because they are the workflows with **no cost row** - invisible to every cost and failure analysis in this corpus.

## The seven

| workflow | what it does | writes? | last run | cost row |
|---|---|---|---|---|
| `ops-ftp-docroot-test` | "write probe, delete probe" | **YES - uploads a file into the docroot, then deletes it** | 2026-11-26T19:21Z | **none** |
| `ops-ftp-php-test` | "uploads a trivial .php beside `_db_export_tmp.php`, fetches it, then removes both" | **YES - executable code to production** | 2026-11-26T19:24Z | **none** |
| `ops-ftp-docroot-probe` | read-only docroot probe | no | 2026-11-26T09:37Z | none |
| `ops-ftp-locate` | read-only locate probe | no | 2026-11-26T09:46Z | none |
| `ops-ftp-matrix` | read-only credential matrix over **10 distinct FTP secrets** | no | 2026-11-26T09:39Z | none |
| `ops-ftp-names` | read-only filename probe | no | 2026-11-26T19:28Z | none |
| `ops-htaccess-audit` | read-only .htaccess audit across 50webs + GoDaddy | no | 2026-11-26T19:31Z | none |

All seven are `workflow_dispatch` only - nobody can trigger them but a maintainer - and all were built to investigate one
question: *"`db-sync-to-mirror` uploads `_db_export_tmp.php` and the URL 404s - does the put land?"*. That question is from
2026-11-26.

## Why the write probes matter more than their runtime

`ops-ftp-php-test` uploads a `.php` file into the **served** directory of `findtorontoevents.ca` and then fetches it over
HTTP. That is the correct way to test whether PHP executes in the docroot. It is also, by construction, **placing
executable code on a live public host**, and its cleanup runs *after* the fetch.

Three ways that ends badly, none of them hypothetical:

1. The job is cancelled, times out, or the FTP connection drops between `put` and `rm` -> a stray `.php` stays on the
   production docroot until someone notices.
2. Anyone who can trigger the workflow (any maintainer, or a compromised token) can upload a file of their choosing into
   that same directory, because the credential is scoped to the whole docroot, not to the probe.
3. **No cost row means it never appears in any analysis.** I found these only because I went looking for the
   *absence* of `cost` - the corpus's own "most expensive / highest risk" ranking cannot see them at all.

## Disposition recorded

All seven are marked **`ONE_OFF_ARCHIVE`** in `meta.json` (the corpus's existing vocabulary for "finished investigation,
kept for the record"), with the reason in `verdict_note`. `ONE_OFF_ARCHIVE` rises 30 -> **37**.

**Not disabled here.** Disabling a workflow is a repository state change to tools another agent built, and the two write
probes may still be wanted if the 404 investigation is open. The recommendation is explicit and cheap to act on:

* **`ops-ftp-php-test`, `ops-ftp-docroot-test` - disable now.** The investigation is 13 days old, both have runs recorded,
  and their standing capability is "upload executable code to production". If the question reopens, a dispatch-only
  probe can be re-enabled in one click.
* **`ops-ftp-matrix` - disable or rotate.** Ten FTP secrets referenced by one read-only probe that has not run since
  2026-11-26 is credential breadth with no ongoing value.
* The other four are read-only and inert; leaving them enabled costs nothing but they should stay `ONE_OFF_ARCHIVE` so no
  future reviewer mistakes them for live tooling.
