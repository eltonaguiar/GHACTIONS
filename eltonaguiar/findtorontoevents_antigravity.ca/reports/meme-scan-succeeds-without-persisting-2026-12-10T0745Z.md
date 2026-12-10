# 2026-12-10T07:45Z — a green `Scan meme coins` step does not mean the scanner persisted anything

## The measurement

Three scans, all `Scan meme coins = success`:

| run | started | scanned according to its own log | `last_scan` afterwards |
|---|---|---|---|
| `48478620691` | 05:19 | `Tier 1 found: 8/7`, `Deep analyzed: 12` | **21:39 - unchanged** |
| `48487419637` | 06:26 (dispatch) | `Tier 1 found: 6/7`, `Deep analyzed: 7` | 06:26:50 - advanced |
| `48494947380` | 07:21 (schedule) | scan step success | **06:52:40 - unchanged** |
| `48497186213` | 07:36 (dispatch) | scan step success | **06:52:40 - unchanged** |

Live `action=stats` at 07:41Z: `total_scans 133`, `last_scan 2026-12-10 06:52:40` (**48 min old**). Since 05:37 the counter
moved 130 -> 133 - **three** advances across six scans that each reported success.

## Why this could not be answered before

The counters live on the server. Comparing them across runs hours apart cannot separate "this run persisted nothing" from
"another run did the work", and the scan step prints a success summary either way.

## Fix (PR #1930, validated on main)

Two telemetry steps bracket the scan inside one run:

- **Capture ledger counters (pre-scan)** - same trigger as the scan, `action=stats` with `&_=$(date +%s)` to defeat
  caching, `PRE_SCANS` to `$GITHUB_ENV`.
- **Verify the scan advanced the ledger** - `if: always()`, reads it again, prints
  `total_scans: before=X after=Y (scan step: ...)` and warns when the scan succeeded and the counter is identical.

First run on `main` (`48497186213`):

```
pre-scan total_scans=133
total_scans: before=133 after=133 (scan step: success)
##[warning]before=133 after=133 - the scan step accepted the reply, but the ledger counter is unchanged,
            so nothing was persisted for this run
```

The warning is a GitHub annotation, and the first run it observed was already a real instance of the defect.

## Failure handling

`n=$( { curl ... || printf ''; } | python3 -c "...json.loads only for bodies starting with '{'..." || printf '')` - an
unreachable endpoint or non-JSON body yields `unknown` and never fails the job. Telemetry must not gate a production scan.
Verified under `bash -e`: advance -> no warning, no-advance -> warning, skipped -> no warning, curl exit 7 -> `unknown`,
non-JSON -> `unknown`.

## What remains unexplained

Why the endpoint reports a successful scan without writing. Candidates: the scan's own `db_recorded` flag, a race between
concurrent runs (06:51:04 and 06:52:06 fired two overlapping schedule runs), or a silent DB error inside the PHP. The
counter instrumentation now makes the symptom countable per run; it does not diagnose the server side.

**Consequence for the numbers:** with 3 advances in 6 scans, the scanner's `total_scans`, `last_scan` and every statistic
derived from them lag reality by an unknown factor, and `/audit` reads the same endpoint.
