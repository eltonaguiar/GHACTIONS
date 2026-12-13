# badge-only T158 - `deals-refresh`

- run: [48464153603](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48464153603)
- event: `workflow_dispatch` created `2026-12-10T03:24:46Z`
- verdict: SILENT_FAILURE
- cited (runtime log line, verbatim): `Last updated: 2026-02-10T22:00:00-05:00 / WARNING: 5 deal(s) may have expired! / (job exits 0)`
- run id resolved from this workflow's own `deals-refresh.yml` runs endpoint (`?branch=main`)
- note: Name/claim mismatch: the workflow called deals-refresh contains exactly one job, `verify-deals`, and no step that writes or refreshes the dataset. It passes while the API it checks reports `Last updated: 2026-02-10T22:00:00-05:00` - ten months stale at review time - and serves 5 expired entries inside active_today (FREE Ghirardelli Chocolockets 2026-02-10, Roy Thomson Hall Free Concert 2026-02-10, Chick-fil-A Free Iced Coffee 2026-02-28, FREE CeraVe Full-Size Moisturizer 2026-02-27, McCain FryDay Free Meal 2026-03-01). The check prints WARNING and exits 0, so the stale dataset can never fail the job. What is measured: no refresh step exists, last_updated is stale, 5 expired deals are served as active. What is NOT established: whether last_updated is a maintained field or a static literal in deals.php.
- next run must show: either a refresh step that commits/uploads a dataset with a current last_updated, or the WARNING promoted to ::error so staleness is visible
- reviewer: hermes-deepseek-flash / badge-only batch T158 2026-12-13 17:26 EST
