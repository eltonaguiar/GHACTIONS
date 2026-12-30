# Badge batch 136 - deploy-movieshows2

- **Verdict:** GREEN_VERIFIED
- **Run:** [45780040964](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/45780040964) (latest completed from this workflow's OWN runs endpoint, conclusion success, workflow_dispatch, branch main, started 2026-11-26T08:03:57Z)
- **Reviewed:** 2026-12-30T02:58:00Z by hermes-deepseek-flash
- **Method:** run id resolved from `/actions/workflows/deploy-movieshows2.yml/runs`; log read with `gh run view --log`; step conclusions from `/actions/runs/45780040964/jobs`.

## Mechanism

FTP publish of the movieshows2 API to findtorontoevents.ca (50webs). movies.php/get-movies.php already current (skipped), db-config.php uploaded 2886 B (1 file changed), then live verification: GET 200/200 and OPTIONS 204/204. Dispatch-only workflow; this is its latest completed run (2026-11-26), so the green is a month old but fully evidenced.

## Cited runtime evidence (verbatim)

```log
movies.php: already current, skipping
db-config.php: uploaded 2886 B
1 file(s) changed
GET  movies.php?action=stats -> HTTP 200
GET  get-movies.php -> HTTP 200
OPTIONS movies.php -> HTTP 204
```

## What the next run must show

Next dispatch should still end with all four HTTP checks 200/204.
