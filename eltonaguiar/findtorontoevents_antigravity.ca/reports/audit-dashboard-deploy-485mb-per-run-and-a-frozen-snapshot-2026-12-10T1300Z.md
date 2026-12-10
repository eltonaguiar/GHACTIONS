# The audit-dashboard deploy uploads 485 MB per run — and 17% of it is one file dated 2026-12-03

**Measured 2026-12-10T13:00Z** by parsing the deploy step's own `[host] NNNB -> path` lines out of the log of the last
successful run, `48504566889` (deploy window 09:30:06Z → 10:06:40Z). Not estimated.

## Where the 36–48 minutes goes

| class | files | MB | share |
|---|---|---|---|
| other json | 1,109 | 334.4 | 68.9% |
| research `run_<timestamp>` (immutable) | 7,961 | 76.5 | 15.8% |
| payload (`dashboard_data.json` ×3 hosts) | 3 | 64.1 | 13.2% |
| non-json (js/css/html/php) | 94 | 10.4 | 2.1% |
| **total** | **9,167** | **485.4** | 100% |

Largest single items, each sent to all three hosts every run:

| file | bytes | ×3 hosts |
|---|---|---|
| `dashboard_payload.json` | 29.6 MB | 89.0 MB |
| **`dashboard_data.snapshot-2026-12-03.json`** | **27.3 MB** | **81.8 MB** |
| `dashboard_data.json` | 21.4 MB | 64.1 MB |
| `pf_registry.json` | 18.5 MB | 55.5 MB |

The three hosts run **in parallel** and finish within **13 seconds** of each other (10:06:27 / :39 / :40), so the time is
not serialisation — it is per-file FTP round trips against ~3,620 files per target.

## The asymmetry that makes it a defect

The same 21.4 MB payload **downloads in 1.1 s** from the live host (the server already serves it gzip-compressed —
`Content-Encoding: gzip`, 1,132,131 B on the wire) while taking **~36 min to upload** over FTP. A 150× gap between the
read and write path of the same bytes. Compressing the *upload* would not help much, because the payload is only 13% of
the transfer — the cost is the file count, not the payload size.

## Fixed today, and already fixed by someone else

- **`dashboard_data.snapshot-2026-12-03.json`** — a frozen dated backup matched by the bare `data_dir.glob("*.json")` —
  was re-sent to all three hosts every run, **81.8 MB of traffic for a file that cannot change**. PR **#2023** holds
  snapshot files out of the normal loop and uploads them only when the remote copy is *positively* absent (`ftp.size()`
  must return a number; if the server has no `SIZE` it uploads as before, so a new snapshot still lands first time).
  **PENDING VALIDATION** — the next run must print `…already on host (27259962B) — frozen snapshot, not re-sent` three
  times. Not in `_state/validated-fixes.json` until that run exists.
- **The 460 immutable `research/**/run_<timestamp>/` dirs (7,961 files)** are *already* fixed on main by a 2026-12-10
  comment at the `rglob("*")` walk, which names `uploaded=3220 skipped_old=0` as the symptom. This report measures the
  same thing from the deploy log and confirms the fix's premise; it does not re-fix it.

## What is left, and why it is not a code fix

`dashboard_payload.json` (29.6 MB) + `dashboard_data.json` (21.4 MB) must be uploaded because both change every run.
That is ~178 MB of unavoidable traffic per run across three hosts. The only remaining levers are fewer runs (6/day → 4/day)
or not deploying an internal payload the site may not read — the second needs a consumer check, not a glob change.

## Method note

Counting uploads from the log requires matching the *emitted* line format `[<real host>] <bytes>B -> <path>`. The deploy
step is a 953-line Python heredoc, so the log also contains the **source** of those print statements; a naive grep for
`dashboard_data.json` counts source lines and inflates the total by an order of magnitude.
