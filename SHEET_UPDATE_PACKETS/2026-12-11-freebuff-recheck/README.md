# Sheet update packet — 2026-12-11 four-repo re-check

Three rows changed state today. This packet exists because the seat that produced it
(freebuff/buffy) has no `googledrive` connector, and
`eltonaguiar/findtorontoevents_antigravity.ca/SHEET_WRITE_GUIDANCE.md` says a seat without
the connector must record the exact writes in the repo rather than report a cell as
written.

Spreadsheet `19W1UY08XNUKXhkmgCbaTXDFPohOq7jzrq2-wo9uFMoM`, tab `'GH ACtions'`, gid
`1120153637`.

## What to apply

| row (mirror) | slug | change |
|---|---|---|
| 437 | torontoevent-rapid-validation | `GREEN_VERIFIED/STABLE` -> `RED/NEEDS_ACTION`, last run `failure` |
| 48 | ci-tests | `FinalState NEEDS_ACTION` -> `STABLE`, last run `success` |
| 131 | alpha-engine-live | last run refreshed to the 12:37Z `success` + the #2154 phase-timing note |

Full A1 ranges and exact strings are in `PACKET.json`.

## Rules this packet follows

1. **Re-resolve the row first.** The row numbers come from
   `DEDUP_APPROACH/feedback_v2/draft/sheet_fix/FIX_sheet_gid1120153637_full.csv`
   (generated 2026-12-09). Before writing, read `'GH ACtions'!A1:A458` and take
   `row = index of the slug + 1`. If a slug is missing or the A column does not match,
   stop — the sheet was restructured, and this packet's row numbers are void.
2. **One row per call, dimensions exact.** Each `range` in the packet has a matching
   `values` array of length 1. Do not batch the three rows into one call.
3. **Verify by content.** Read the range back and compare `formattedValue`, not
   `updatedRows`.
4. **Do not restructure.** No header edits, no reordering, no column rewrites.
5. **Only these three rows.** `conflict-marker-check`, `f821-gate` and the watchdogs were
   already `GREEN_VERIFIED/STABLE`; their 14:00Z red appearances were `cancelled` runs from
   the merge burst, so re-stamping them would claim a review that did not happen.

## Why torontoevent-rapid-validation is RED and not a flake

Run `48797706150` (2026-12-11T14:00:21Z), and `48787728411` at 13:00:23Z, and every run
back to 2026-12-09T08:59:10Z. Last success 2026-12-07T06:46:16Z.

```
Uncaught mysqli_sql_exception: Access denied for user '***'@'132.148.176.163' (using password: YES)
  in /home/od9pbhr321dt/public_html/rapid_validation/api/run_validation.php:66
##[error]the engine has never recorded an update (last_updated=Never)
```

`rapid_validation/api/db_config.php` is absent from the repo, so the endpoint falls back to
placeholder credentials. The workflow's own "Write torontoevent.net DB config" step already
measured the same refusal (`Access denied for user 'ejaguiar1_events'@'localhost'`).

This is **not** the 2026-12-11T12:43:36Z rotation of `TORONTOEVENT_DB_USER` /
`TORONTOEVENT_DB_PASS` — the workflow had been red for two days before that.

Owner action, either one closes it: grant remote MySQL access for `132.148.176.163` to the
events user, or place a correct `rapid_validation/api/db_config.php` on the host.

## Evidence

- `reviews/2026-12-11-recheck-1425Z-four-repos.md`
- `data/live-state-2026-12-11T1425Z.json`
