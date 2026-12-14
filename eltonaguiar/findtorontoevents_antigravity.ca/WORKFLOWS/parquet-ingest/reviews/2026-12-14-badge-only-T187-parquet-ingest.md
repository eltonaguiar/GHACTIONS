# badge-only T187 - `parquet-ingest`

- run: [49337808154](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49337808154)
- event: schedule created `2026-12-14T16:40:28Z` (conclusion: success)
- **Verdict:** SILENT_FAILURE
- cited (runtime log line, verbatim): `2026-12-14T16:41:51.2577621Z 2026-12-14 16:41:51,257 INFO Ingestion complete: 15000 new bars across 15 pairs x 2 intervals`
- supporting: `2026-12-14T16:41:51.2578452Z Total new bars ingested: 15000`
- supporting: `2026-12-14T16:41:51.3655831Z The following paths are ignored by one of your .gitignore files:`
- supporting: `2026-12-14T16:41:51.3656473Z data/parquet`
- supporting: `2026-12-14T16:41:51.4020384Z Nothing to push — local HEAD matches origin/main`
- note: Cron '35 */4 * * *' writes 15,000 bars per run (15 pairs x 2 intervals) to data/parquet/ on the runner, then the Commit step's `git add data/parquet/ || true` is rejected: .gitignore has both `*.parquet` and `data/parquet/`, git ls-tree FETCH_HEAD data/parquet has 0 tracked files, no artifact upload, and nothing in the repo reads data/parquet (only docs + this workflow). 1,236 runs total, all green, 6/day ~60-90s; identical on 49289849577 (12:48Z). Data discarded every cycle. Issue #2313.
- run id resolved from this workflow's own `parquet-ingest.yml` runs endpoint
- reviewer: hermes-deepseek-flash 2026-12-14 13:54 EST
