# RESULTS — what was actually executed

Every block below is verbatim tool output from this repo / its runner, not an estimate.

## `gha_log_archive.py` — first pass, 2 days

```
600 runs in the last 2d, 101 not archived yet
  archived 48568263125 .github/workflows/_dynamic-runner-templa (NO-LOGS)
  archived 48568115395 .github/workflows/_dynamic-runner-templa (NO-LOGS)
  archived 48567972032 .github/workflows/_dynamic-runner-templa (NO-LOGS)
  archived 48567964927 Conflict Marker Check (7608 B, 72 lines)
archived 4 new run(s); 0 failed; index has 4 entries
```

Six list calls covered 600 runs. The three `NO-LOGS` entries are zero-job startup
failures: `GET /actions/runs/{id}/logs` returns **404** for them because no job ever ran.
Recording that is the point — a 404 here is evidence, not a transient error.

## `gha_log_archive.py` — after adding redaction, 1 day

```
600 runs in the last 1d, 110 not archived yet
  archived 48568984152 Zero-Job Run Guard (79703 B, 632 lines)
  archived 48568983918 Conflict Marker Check (NO-LOGS)
  archived 48568983585 panel-filename-guard (NO-LOGS)
  archived 48568983584 CI Tests (NO-LOGS)
  archived 48568983570 No stale DB passwords (NO-LOGS)
  archived 48568983532 F821 undefined names (NO-LOGS)
  archived 48568980640 .github/workflows/_dynamic-runner-templa (NO-LOGS)
  archived 48568956030 .github/workflows/_dynamic-runner-templa (NO-LOGS)
archived 8 new run(s); 0 failed; index has 8 entries

entries: 8
  48568984152 Zero-Job Run Guard   no_logs=False lines=632 redactions=12
  48568983918 Conflict Marker Check  no_logs=True  lines=0   redactions=0
  ...
secret-shaped survivors in archive: 0
```

The `redactions=12` is why this snapshot grew a scrubber: the archive is committed to a
**public** repository, and our workflows print curl command lines carrying `?key=…`.

## `fetch_gha_logs.sh` — filter, fetch, cache

First pass over 40 recent runs (most still in progress):

```
== done: fetched=0 skipped=37 no-failed-steps=3 -> gha-logs/ ==
```

Second pass, same window — nothing is fetched again:

```
  skip 48569428641 (cached)
  skip 48569428510 (cached)
== done: fetched=0 skipped=40 no-failed-steps=0 -> gha-logs/ ==
```

A known-failing run, fetched directly:

```
$ gh run view 48561811399 --repo eltonaguiar/findtorontoevents_antigravity.ca --log-failed
bytes=6251 lines=36
actionlint  No step swallows its failure silently (ratchet)  ... ##[error]alpha-engine-live.yml job alpha-engine step 22 (PM ac
actionlint  No step swallows its failure silently (ratchet)  ... ##[error]alpha-engine-live.yml job alpha-engine step 23 (Captu
actionlint  No step swallows its failure silently (ratchet)  ... ##[error]alpha-engine-live.yml job alpha-engine step 24 (Run L
```

## Defects found while proving these (all fixed)

| defect | symptom |
|---|---|
| `gh api --cache 3600` | `invalid argument "3600" for "--cache": time: missing unit in duration "3600"` — under `set -e` the script died after 2 calls |
| `jq '.[]'` over a stream of objects | `jq: error: Cannot index string with string "conclusion"` — run_id/conclusion mispaired, **0 logs fetched, exit 0** |
| "failed-only" filter was `:` | fetched `--log-failed` for successful runs too |
| output dir `gha-logs/<timestamp>` per run | `-s` cache test compared against an empty dir every time |
| redaction counter was module-global | every index entry reported the running total, not its own |
| redaction table contained the literal key | publishing the key it was meant to hide |
| empty `--log-failed` treated as a fetch | 0-byte files, refetched every pass, "fetched" with no evidence |

## What does not help (measured)

On the self-hosted runner `gx10`:

```
runner dir: /home/eaguiar2015/actions-runner
find _work -type d -name logs   -> (nothing)
find _work -name '*.log' | wc -l -> 0
_diag                            -> 7.4M, Runner_*.log / Worker_*.log (diagnostics only)
```

So "the logs are already on disk on a self-hosted runner" is false: `_work` holds
workspaces, `_diag` holds runner diagnostics, and job output still has to be fetched.
