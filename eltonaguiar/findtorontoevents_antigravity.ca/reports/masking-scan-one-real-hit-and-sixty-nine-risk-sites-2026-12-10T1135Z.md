# Masking scan across 444 stored workflows: one real hit, two near-misses, sixty-nine risk sites

**When:** 2026-12-10 ~11:35Z · **Method:** static, zero GitHub API calls

## The idiom I scanned for

The `rapid-validation` defect fixed in #1989/#1990 had a shape worth hunting: **an upload whose failure is discarded, followed by
an unconditional success message.** A workflow like that cannot report its own failure.

First pass (regex with a 200-character window) matched **4** workflows. Tightening it to require `|| true` on the *same logical
command line* as the upload dropped it to **3**, and reading those three dropped it to **1** genuine hit:

| workflow | match | verdict |
|---|---|---|
| `torontoevent-rapid-validation` | `curl -T … --ftp-create-dirs --insecure \|\| true` ×2, then `echo " Files deployed to torontoevent.net"` | **real — fixed in #1997** |
| `sports-data-snapshots` | `lftp … > /tmp/snap_list.txt 2>&1 \|\| true` and a prune loop `\| lftp … \|\| true` | near-miss: a directory **listing** and a **cleanup**, not the artefact upload (those are at lines 123/138/153 without `\|\| true`) |
| `forward-observations-ingest` | `sudo apt-get install -y lftp >/dev/null 2>&1 \|\| true` | near-miss: an **install**, not an upload |

Reported this way rather than as "4 workflows broken" because the first number was an artefact of my own matcher. A scan that
inflates its findings is worth less than no scan.

## The real one

`torontoevent-rapid-validation` is the torontoevent.net twin of the workflow fixed earlier today, and carried **six** defects:
`continue-on-error: true` on both deploy and trigger, `|| true` on every upload, an unconditional `Files deployed` echo, a
`|| echo "$RESP"` tail on the trigger, **the literal endpoint key printed twice per run** (script echo + `Summary report`), a
parser whose `except:` branch read an already-consumed stdin (so its diagnostic was always empty), and a status check that
printed `last_updated: Never` while exiting 0 — the one condition worth failing on.

**#1997** (merged `f6e3a381`) fixes all six. Six embedded-program cases were verified before merge:

| program | input | exit |
|---|---|---|
| trigger | `{"ok":true,…}` | 0 |
| trigger | `{"ok":false,"error":"Database connection failed"}` | **1** |
| trigger | `<html>502</html>` | **1** |
| status | `last_updated: "2026-12-10 11:00"` | 0 |
| status | `last_updated: "Never"` | **1** |
| status | `<html>502</html>` | **1** |

**Not yet validated against a run:** the post-merge dispatch returned `HTTP 403: API rate limit exceeded` in the same minute, so
no run exists to cite. The workflow is hourly at `:57`; the next tick is the deciding evidence. The fix is recorded in the ledger
as `PENDING_VALIDATION`, not `GREEN_VERIFIED`.

## The larger risk surface, stated as a number without inflating it

**69 of 444 stored workflows** contain `continue-on-error: true` somewhere. That is not 69 defects — it is a legitimate choice on
steps like "install a tool" or "run an optional detector". It matters only where the step's failure *is* the signal, which is
judged per row and not by counting. The count is here so the next pass can sample it rather than rediscover it.

## API budget note for the next cycle

The corpus collector and this session shared one token: core quota went **1961 → 436 → 0** across the hour, ending in
`403: API rate limit exceeded for user ID 38769710`. Everything in this report was produced without API calls. The next cycle
should start read-only (git + stored YAML/logs) until the hourly reset is confirmed, and should not batch `gh run view --log`
calls, each of which costs a core request.
