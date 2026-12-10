# PR #2023 dashboard snapshot review

Reviewed 2026-12-10, PR head `3361c9faf778f4147418625b764cf312395eea18`. Review only; no workflow fix or merge.

## Verdict: needs changes

1. The `torontoevent.net` deploy function uses `/audit/data` ([lines 1749-1750, 1771-1774 and 1828-1829](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/3361c9faf778f4147418625b764cf312395eea18/.github/workflows/audit-dashboard.yml#L1749-L1774)), but the new snapshot code references `SITE_ROOT` at [lines 1809-1820](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/3361c9faf778f4147418625b764cf312395eea18/.github/workflows/audit-dashboard.yml#L1809-L1820). That variable is local to the other two deploy functions, not defined in this function or at module scope. Its `NameError` is caught both on lookup and upload, so snapshots are removed from the normal loop and never uploaded to this host, even when missing; the log only prints a failed snapshot message. Use the actual root-relative `/audit/data` destination and check upload results.
2. All three new skip checks accept *any* remote size, including zero or a partial upload ([lines 1612-1625](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/3361c9faf778f4147418625b764cf312395eea18/.github/workflows/audit-dashboard.yml#L1612-L1625), [1807-1820](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/3361c9faf778f4147418625b764cf312395eea18/.github/workflows/audit-dashboard.yml#L1807-L1820), [2000-2013](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/3361c9faf778f4147418625b764cf312395eea18/.github/workflows/audit-dashboard.yml#L2000-L2013)). The existing uploader uses direct `STOR` and explicitly checks for truncated transfers ([lines 1436-1462](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/3361c9faf778f4147418625b764cf312395eea18/.github/workflows/audit-dashboard.yml#L1436-L1462)). If a transfer is interrupted and leaves a partial file, later runs would permanently skip repairing it. Require the remote size to equal the local size at minimum; where integrity is required, use a digest or atomic upload/rename. No actual truncated remote file has been established.

## Run evidence

Workflow 281988696 is active. Latest run at review time was [48545724713](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48545724713), scheduled at 12:27 UTC on 2026-12-10, still in progress at inspection, head `f67e19d55d38cdddcb12202154e1a7b32726f2ad`. Latest completed run [48504566889](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48504566889/job/149018093513), head `2f9a80e2287e3c9add6c576bdf234e49c4a3391e`, concluded success. Its redacted `gh run view --job 149018093513 --log` line numbers were 8678, 8739 and 16307: each host uploaded 27,259,962 bytes for `dashboard_data.snapshot-2026-12-03.json`, with torontoevent.net using `/audit/data`. Line 4154 reported a single-class model `ValueError` in the same successful run, previously tracked by the assigned owner. The line numbers refer to the numbered CLI job log, not GitHub source lines.

Tracker ownership: `audit-dashboard` is assigned to `hermes-deepseek-flash-psc`; this PR review does not change that assignment or its status. PR checks were not all complete at initial inspection. No claim is made that the PR ran on a production deploy.

Selected log excerpts (timestamps UTC; no credentials):

```text
4154  09:20:15.9032731 ValueError: y contains 1 class after sample_weight trimmed classes with zero weights, while a minimum of 2 classes are required.
8678  09:30:45.5644024 [findtorontoevents.ca] 27259962B -> /findtorontoevents.ca/audit/data/dashboard_data.snapshot-2026-12-03.json
8739  09:30:54.4538693 [torontoevent.net] 27259962B -> /audit/data/dashboard_data.snapshot-2026-12-03.json
16307 09:55:55.7859158 [tdotevent.ca] 27259962B -> /tdotevent.ca/audit/data/dashboard_data.snapshot-2026-12-03.json
```
