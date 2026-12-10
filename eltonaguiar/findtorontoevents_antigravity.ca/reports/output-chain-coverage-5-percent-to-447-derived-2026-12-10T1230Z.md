# "Where does the output go?" was answered for 5% of rows — now derived for 447

**When:** 2026-12-10 ~12:30Z · **New tool:** `tools/derive_output_chains.py` · **Runtime:** 56 s for 447 rows

## The gap

`output_chain` is the corpus's answer to the user's standing question — *where does this workflow's output go, and does anything
read it?* Measured on `origin/main` before this cycle:

| | |
|---|---|
| rows | 460 |
| rows with a curated `output_chain` | **23 (5.0 %)** |
| of those 23, `non_writer_readers` = 0 | 13 |
| of those 23, states | `none` 9, `orphaned` 4, `partial-api` 4, `uncommitted` 3, `empty-producer` 2, `dropped` 1 |

The field was hand-written and the gate only demands it for non-green verdicts, so 95 % of rows never got an answer.

## What the tool derives

`tools/derive_output_chains.py` reads each row's stored `workflow.yml` (kept current by `refresh_workflow_yaml.py`), extracts
concrete data paths from every `git add`, verifies each path exists on `origin/main`, and counts code files (`.py`/`.php`/`.js`)
that reference the basename. It writes to a **separate key**, `output_chain_auto`, so no curated chain is ever overwritten.

| derived state | rows | meaning |
|---|---|---|
| `none` | **277** | no concrete data path in any `git add` |
| `wired` | **153** | commits ≥1 file that exists on main and is referenced by code |
| `uncommitted` | 14 | `git add`s paths that do not exist on main |
| `writer_only` | 3 | commits a file that nothing but the writer references |

## The limitation that matters more than the numbers

**`none` does not mean "produces nothing".** It means *no output is committed to git*. A large share of these workflows write to
MySQL or to a PHP endpoint on findtorontoevents.ca, which this tool cannot see — and that is exactly the mistake I made yesterday,
when I called a 692 KB file "orphaned with 0 readers" and then found the writer reads it back.

So the tool emits a **candidate** chain, in its own vocabulary (`wired`/`writer_only`/`uncommitted`/`none`), never the curated
states (`orphaned`/`empty-producer`/`partial-api`/`dropped`). A grep is not a reading of the script. The 277 `none` rows are a
work queue for a human or a browser check, not a verdict.

## What is immediately useful

- **`writer_only` (3 rows)** — commits data that only its own writer references. This is the exact shape of
  `prediction-quality-tracker`, so each one needs the same treatment: read the script and decide whether it is state persistence
  (legitimate, required on ephemeral runners) or a genuine orphan.
- **`uncommitted` (14 rows)** — `git add`s a path that is not on main. Either the producer never ran, or the path is wrong. Cheap
  to check, and it is a silent failure when it happens.
- **`wired` (153 rows)** — now carry a measured reader count, which is what the frequency question needs: `winner-pattern-scanner`
  and `momentum-catcher` show ~400 references (inflated by a shared basename like `active_picks.json`), while
  `sustained-gainer-scan` shows exactly **1**.

## Caveat on reader counts

Readers are counted by **basename**, so a file called `active_picks.json` inherits the 397 references of the canonical one. Treat
high counts as "a file with that name is widely read", not "this exact path is widely read". The per-path detail is stored in
`output_chain_auto.per_path` for anyone who needs the precise answer.

## Next step

Run the tool each cycle — it costs under a minute — and convert the `writer_only` and `uncommitted` rows from candidates into
curated verdicts as they are read. Coverage of *measured* chains is now 447/447; coverage of *interpreted* chains is still 23, and
that is the honest number to quote.
