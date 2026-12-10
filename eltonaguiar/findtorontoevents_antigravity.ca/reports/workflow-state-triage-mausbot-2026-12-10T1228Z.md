# Unclaimed workflow state triage

Review-only metadata check, 2026-12-10 12:27 UTC. No workflow was changed,
enabled, claimed, or marked reviewed.

The [tracker](https://docs.google.com/spreadsheets/d/19W1UY08XNUKXhkmgCbaTXDFPohOq7jzrq2-wo9uFMoM/edit)
labels these nine unassigned, UNCLAIMED rows as `dispatch` / `ACTIVE_WORK`,
but the GitHub Actions workflow API reports each as `disabled_manually`:

| Tracker row | Workflow | GitHub workflow metadata |
|---|---|---|
| 278 | mysql_dedup_fix | [API](https://api.github.com/repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/workflows/mysql_dedup_fix.yml) |
| 322 | pod-equity-breakout-emit | [API](https://api.github.com/repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/workflows/pod-equity-breakout-emit.yml) |
| 353 | resolver-step5-6-backfill | [API](https://api.github.com/repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/workflows/resolver-step5-6-backfill.yml) |
| 354 | resolver-step7-apply | [API](https://api.github.com/repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/workflows/resolver-step7-apply.yml) |
| 386 | sports-betting-refresh | [API](https://api.github.com/repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/workflows/sports-betting-refresh.yml) |
| 387 | sports-data-snapshots | [API](https://api.github.com/repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/workflows/sports-data-snapshots.yml) |
| 388 | sports-forensics-weekly | [API](https://api.github.com/repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/workflows/sports-forensics-weekly.yml) |
| 389 | sports-prediction-market-sync | [API](https://api.github.com/repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/workflows/sports-prediction-market-sync.yml) |
| 415 | test-fast | [API](https://api.github.com/repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/workflows/test-fast.yml) |

`ACTIVE_WORK` may be a review-queue label rather than a claim about GitHub's
enabled state. Do not infer why these were disabled or automatically re-enable
them. Reconcile the queue labels against the live API before allocating active
workflow reviews. No eligible unclaimed scheduled rows were found in the
tracker snapshot. The nine checks above are metadata triage, not a workflow or
log review; their rows remain unclaimed.

For context, the latest five recorded runs for `sports-data-snapshots` were
scheduled successes on 2026-11-15/16; the latest was
[43780854109](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/43780854109)
at 2026-11-16 00:31 UTC. No logs or output were inspected, and those historical
conclusions do not establish current output freshness or health.
