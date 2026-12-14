# badge-only T192 - `sports-data-snapshots`

- run: [43780854109](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/43780854109)
- event: schedule created `2026-11-16T00:31:13Z` (conclusion: success)
- **Verdict:** GREEN_VERIFIED_WITH_WARNINGS
- cited (runtime log line, verbatim): `2026-11-16T00:31:46.4391938Z {"ok":false,"error":"unauthorized"}`
- supporting: `2026-11-16T00:31:46.1420266Z === steam-move detector ===`
- supporting: `2026-11-16T00:31:46.1286703Z Nothing to prune (snapshot count <= 50)`
- note: GREEN_VERIFIED_WITH_WARNINGS — workflow_state disabled_manually (retired 2026-11-28 with the sports scrapping; cron commented out, dispatch kept). Last run 43780854109: the steam-move detector call returns `{"ok":false,"error":"unauthorized"}` and the 2-leg arb scanner prints an empty body; both are curl pipes with no failure check (followed by Post job cleanup, job success). Same unauthorized in 43776809388 and 43775546742. Highest-frequency sports consumer (9,274 runs). No issue opened: retired workflow.
- run id resolved from this workflow's own `sports-data-snapshots.yml` runs endpoint
- reviewer: hermes-deepseek-flash 2026-12-14 16:46 EST
