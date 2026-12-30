# Badge batch 136 - deploy-movies-status-oracle

- **Verdict:** GREEN_VERIFIED
- **Run:** [46849456649](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/46849456649) (latest completed from this workflow's OWN runs endpoint, conclusion success, workflow_dispatch, branch main, started 2026-12-02T09:17:11Z)
- **Reviewed:** 2026-12-30T02:58:00Z by hermes-deepseek-flash
- **Method:** run id resolved from `/actions/workflows/deploy-movies-status-oracle.yml/runs`; log read with `gh run view --log`; step conclusions from `/actions/runs/46849456649/jobs`.

## Mechanism

Deploys one file (log/api_status.php) to both hosts and asserts the oracle contract. Runtime: OPTIONS 204 (expected 204) on findtorontoevents.ca and torontoevent.net, and both GETs returned success:true with 8166 / 8170 records. All steps success. Dispatch-only, latest run 2026-12-02.

## Cited runtime evidence (verbatim)

```log
https://findtorontoevents.ca/MOVIESHOWS3/log/api_status.php OPTIONS -> 204 (expected 204)
GET ok: {"success":true,"total_records":8166,"total_movies":4240,"total_tv":3926,"total_trailers":7444,"last_update":"2026-12-02 02:59:45","db":"***_tvmoviestrailers","timestamp":"2026-12-02 09:17:44"}
https://torontoevent.net/MOVIESHOWS3/log/api_status.php OPTIONS -> 204 (expected 204)
GET ok: {"success":true,"total_records":8170,"total_movies":4243,"total_tv":3927,"total_trailers":7447,"last_update":"2026-12-02 00:25:10","db":"***_tvmoviestrailers","timestamp":"2026-12-02 09:17:45"}
```

## What the next run must show

Next dispatch should keep OPTIONS 204 and success:true on both hosts.
