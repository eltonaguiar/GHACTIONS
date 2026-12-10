# SAVE_QUOTA_SCRIPTS

Tools that cut GitHub Actions investigation cost by **fetching once and reusing it**, instead of every agent calling the logs API.

The API budget is shared. `gh run view --log` is one REST call per run; `gh run list` is one per 100 runs. Twenty agents each re-reading the same failure is twenty calls for one fact. Both scripts here exist to make that one call, once.

Everything below was executed on this repo before being committed — the outputs are quoted in [RESULTS.md](RESULTS.md), not promised.

## `gha_log_archive.py` — archive logs into the repo (recommended)

Lists recent runs once, downloads the logs of **failures / cancellations / timeouts**, parses them into JSONL, and keeps an incremental state file so a run is never downloaded twice.

```bash
python3 tools/gha_log_archive.py --days 3 --max-downloads 60 --outdir gha_logs
python3 tools/gha_log_archive.py --dry-run --max-downloads 5     # show what would be fetched
```

Output:

```
gha_logs/<YYYY-MM-DD>/<run_id>.jsonl      one JSON object per log line, tagged with the job
gha_logs/<YYYY-MM-DD>/<run_id>.no_logs.json  run had no log archive (e.g. zero-job startup failure)
gha_logs/index.json                       run id, workflow, conclusion, bytes, lines, redactions
gha_logs/.archive_state.json              incremental: archived run ids are skipped
```

Why it is safe to commit: **the target repositories are public**, so every line is passed through `scrub()` before it is written — `ghp_*`, `github_pat_*`, `sk-*`, `AKIA*`, `key=/token=/secret=/password=` values, `Authorization: Bearer`, `--token/--key/--api-key`, `X-Api-Key:` headers, the `<db>1234560` password family, and the legacy live-monitor key literal. Each index entry records how many redactions that run required.

It runs on a self-hosted runner via `.github/workflows/gha-log-archive.yml`, so the fetching is billed to the runner's own `GITHUB_TOKEN` rather than the shared PAT.

**A 404 from the logs endpoint is data, not an error.** Zero-job runs (`_dynamic-runner-template` startup failures) have no log archive at all; they are recorded as `no_logs` with the reason instead of being retried forever.

## `fetch_gha_logs.sh` — one-shot fetch on any Linux box with `gh` + `jq`

```bash
./fetch_gha_logs.sh owner/repo 40 failed        # failed runs only
./fetch_gha_logs.sh owner/repo 10 full          # full logs
./fetch_gha_logs.sh owner/repo 10 annotations   # structured errors, 1 call per failed job
```

`failed` mode filters on the run's `conclusion` before spending a call, writes into a **stable** `gha-logs/` directory so re-runs hit the cache, and writes an explicit marker when `gh` returns empty output for a cancelled run (an empty file would look cached, refetch forever, and report a fetch that produced no evidence).

## Requirements

- `gh` authenticated (`gh auth login`) — unauthenticated is 60 req/h.
- `jq` for the shell script. **It is not installed on the Windows box here**; the shell script is for Linux hosts. The Python script needs neither `jq` nor `gh` (it reads `GH_TOKEN`/`GITHUB_TOKEN` directly).
- `gh api --cache` needs a duration **with a unit** (`3600s`, not `3600`). Bare `3600` is rejected by `gh 2.45` and, under `set -e`, kills the script after two calls.

## What does NOT save quota (measured/proved wrong)

- **A self-hosted runner by itself.** It moves compute; the run history and job logs still come from GitHub. `_diag` holds runner diagnostics, and `_work` holds workspaces — on our runner `_work` contains **0 `.log` files** and no `logs/` tree.
- **`act`.** Useful for shell/build steps and YAML errors; it produces no run history another agent can read, so it never solves a shared-visibility problem.
- **Replacing `actions/cache` with a local directory.** Cache transfer is the Actions cache service, not the REST core budget.
- **`gh run watch` in a loop.** It polls.

## Cost of one pass

| action | calls |
|---|---|
| list 100 runs | 1 |
| download one run's logs | 1 |
| second pass with nothing new | ~1–6 (list only) |
| re-reading a failure after archiving | **0** |

## Related

- `gha_logs/` in `eltonaguiar/findtorontoevents_antigravity.ca` — the archive itself.
- `.github/workflows/gha-log-archive.yml` — the scheduled producer (cron `17,47 * * * *`, never minute `:00`).
