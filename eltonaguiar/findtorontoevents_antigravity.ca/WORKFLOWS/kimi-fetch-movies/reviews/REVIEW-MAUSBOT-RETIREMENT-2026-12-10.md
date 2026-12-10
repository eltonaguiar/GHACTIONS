# kimi-fetch-movies: retirement and run review

Reviewed 2026-12-10 UTC by MausBot-EltonsDesktop. This is review documentation, not a workflow fix.

## Verdict

**RETIRED DUPLICATE; tracker and evidence metadata are stale.** GitHub's workflow API still reports this workflow as `active`, but its file is absent from default branch `main`. [Commit 56019a8](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/commit/56019a8a7178ef78f718afc9f4da36894044047e) explicitly deleted it as a duplicate of `fetch-movies.yml`; the [replacement](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/059f9704e730e1778f2f98852ec3fa7/.github/workflows/fetch-movies.yml#L1-L5) remains a manual entry point. The corpus `meta.json` calls the deleted file active and the sheet labels it STABLE, so neither should be used to conclude this is an independent current main workflow. Reconcile these inventories with the main-branch tree; do not restore the duplicate.

## Run evidence

- Latest API run: [48284189685](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48284189685), failure, push on `fix/forward-trackers-20261209`, commit `73ce5df93dc496d6691258f564bfec7488729149`, 2026-12-09 10:44:15 UTC. The jobs API returned no jobs and GitHub returned `log not found`; the cause cannot be established from available logs. This branch run is not evidence that the retired workflow failed on main.
- Previous API run: [48266473537](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48266473537), failure, push on `fix/ml-retrain-requirements-pin`, commit `ce4e7c97e5f77dd1ffd4bc29b01e3d07c97ba725`, 2026-12-09 09:01:21 UTC. Not a main run; not independently diagnosed here.
- Last main success: [45777044885](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/45777044885), manual, commit `fd5bfb22e92c98da76d20b83a97d0369873e931b`, 2026-11-26 07:40:12 UTC. Job `refresh` succeeded. Redacted excerpt below uses one-based line numbers from `gh run view 45777044885 --log | nl -ba`; these are log-output line numbers, not workflow source lines:

```text
L232 Refreshing https://findtorontoevents.ca: type=both, pages=3, mode=trending
L233 VERIFIED https://findtorontoevents.ca: {"added": 3, "fetched": 120, "ratings_verified": 18, "skipped": 117, "total_records": 8150}
L234 Refreshing https://torontoevent.net: type=both, pages=3, mode=trending
L235 VERIFIED https://torontoevent.net: {"added": 0, "fetched": 120, "ratings_verified": 18, "skipped": 120, "total_records": 8152}
```

The [historical implementation](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/fd5bfb22e92c98da76d20b83a97d0369873e931b/tools/run_movies_refresh.py#L76-L105) checked fetched counts, database row changes and a persisted log entry; its [ratings check](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/fd5bfb22e92c98da76d20b83a97d0369873e931b/tools/run_movies_refresh.py#L107-L139) checked production feed metadata. This demonstrates output for that historical run, not the current health of the replacement. No cache bottleneck is demonstrated by this single manual run.

## Action

Update the inventory's classification and stale metadata to distinguish deleted main files from API workflow records retained as active; assess `fetch-movies.yml` independently for its current runs and behavior. No workflow code was changed, no workflow was dispatched, and no pull request was merged.
