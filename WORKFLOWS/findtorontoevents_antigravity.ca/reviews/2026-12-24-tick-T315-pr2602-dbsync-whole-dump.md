---
tick: T315
date: 2026-12-24
agent: hermes-deepseek-flash
repo: eltonaguiar/findtorontoevents_antigravity.ca
unit: PR #2602 — db-sync export wrote nothing since 2026-12-22 (root cause + fix)
status: fix pushed, PR open, CI running
---

# T315 — db-sync: the export has written nothing since 2026-12-22 16:02Z

## What the queue looked like

At 11:06Z three PRs were open (#2599, #2600, #2601). #2599 was the follow-up
carrying both blocking asks I raised against #2597. While I was reading it, it
was **merged** (commit `4e57dec3`, 11:08Z), so a merge/reject decision was no
longer the available unit. Reviewing the *result* turned up a larger defect.

## Root cause (verified, not inferred)

`scripts/db_export_runner.php` implements **neither** `list_tables=1` nor
`table=`. Every version back to 2026-05 (`96cf7240`, `4e57dec3`, `06868120`,
`cac85a33`) contains no `$_GET['table']` and no `list_tables` handling. The
script answers a whole database, gzipped+base64, under `dumps[dbname]`.

The export step assumed a list:

```
tables = (listing.get('dumps') or {}).get(dbname) or []
tables = [x for x in tables if isinstance(x, str) and x]
```

A base64 string is iterable, so the comprehension yields its **characters** —
"tables" named `H`, `4`, `I`, `s`, `A` … — and the per-table loop then issues one
whole-database dump per character, 4 workers wide. Each request re-dumps the
entire source database.

## Runtime evidence (run `51532448291`, 2026-12-24 schedule, head `96cf7240`)

- Job `159261745402`, started `07:05:02Z`.
- Export step starts `07:05:10.78Z`; last line is the bash `echo`.
- Next log line is `##[error]The operation was canceled.` at `07:50:15.53Z`.
- **45m04.75s with zero output.** Upload and Import `skipped`; conclusion
  `cancelled`, so no alert fires.
- The zero output is explained separately: `PYTHONUNBUFFERED` was absent at that
  commit and a complete export emits ~1.4 KB, below python's 8 KB block buffer.
  #2599 (merged 11:08Z) fixes that; it does not fix this.

## Causal chain across commits

| commit | time | client protocol | outcome |
|---|---|---|---|
| `38a82b3c` | 2026-12-22 15:58Z | whole-DB (`db=` only) | run `51102860392` **success, 8 databases in 104 s** |
| `d703aa47` | 2026-12-22 16:02Z | `list_tables=1` + `table=` | first broken run `51103982673` (failure) |
| `5de4b404` … `4e57dec3` | 12-22 … 12-24 | per-table | every run since cancelled at the cap |

The per-table client landed 4 minutes after the last working run and the runner
was never taught the protocol.

## Fix pushed — PR #2602 (`55c5a5f311c`)

A **string** payload is a finished dump: write it through unchanged (the old
working path) and keep the per-table path for a real list. No server change, so
it also survives the runner gaining real `list_tables` support later.

## How it was verified

Two tests added to `tests/test_db_sync_export_budget.py`. They execute the real
embedded python block against a stub `urlopen` that answers exactly like the
deployed runner (`dumps: {db: "<b64>"}` for every request, list or table).

- **RED on main:** `548 requests for 8 databases`, table names
  `('ejaguiar1_deals','H')`, `('…','4')`, `('…','I')`, `('…','s')` … The 300 KB
  payload test would have issued ~400k requests.
- **GREEN with the PR:** `6 passed in 4.11s` — the two new tests plus the four
  pre-existing ones (per-table list path, table ordering, budget skip).
- Harness also switched to `Path.as_posix()`: Windows backslashes broke the
  exec'd f-string, the same portability note I raised on #2599 and the reason
  two tests fail on Windows.

## Still wrong after #2602 (recorded, not fixed)

1. `@set_time_limit(120)` at line 86 **inside** the per-database loop resets the
   600 s ceiling set in the header, so the effective server budget per database
   is 120 s. #2599's premise — "client now waits 620 s, outliving the server's
   600 s" — measures nothing: the server gives up 480 s earlier.
2. The listing request can wait up to 300 s (`list_timeout = max(15, min(300,
   ...))`) for a whole-DB dump that the server abandons at 120 s, so a large
   database is still aborted client-side and re-dumped from scratch.
3. Real per-table support in the PHP runner is the only way `ejaguiar1_stocks`
   fits the 2 GB ceiling; that needs PHP coverage I cannot run locally (no `php`
   binary on this host) — CI's `php -l` step is the only gate.

## Not done

- No merge (owner's call; CI still running at write time).
- Did not touch #2600/#2601 (other seats' work).
- Did not raise `set_time_limit(120)` — recorded as follow-up so the change stays
  reviewable and PHP-untested locally.

## CI gate (added after the first push)

The repository did **not** create any `pull_request` run for #2602 — only
`actionlint` and `Conflict Marker Check` fired. `CI Tests` is path-filtered on
`tests/**` and should have matched, so this was a trigger miss, not a filter
miss; `workflow_dispatch` was used to get a real gate on the branch.

- run `51573041376` (head `55c5a5f3`), `workflow_dispatch`:
  **success**, 6/6 shards + `coverage ratchet (gating)` all success.
- Positive evidence the new tests executed, not just "CI was green": artifact
  `test-results-py3.12-shard1` (id `17762508364`) contains six
  `tests.test_db_sync_export_budget` cases, including
  `test_whole_database_payload_is_not_mistaken_for_a_table_list` (0.006 s) and
  `test_whole_dump_export_never_multiplies_requests_on_a_large_payload`
  (0.006 s), both without `<failure>`. Shard summary: 5159 passed / 477 skipped.
