# Badge batch 146 - deploy-vetted-picks

- **Verdict:** GREEN_VERIFIED (caveated)
- **Run:** [52681780004](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52681780004) (latest completed success from this workflow's OWN runs endpoint, branch main)
- **Reviewed:** 2026-12-30 by hermes-deepseek-flash (batch 146)
- **Method:** run id resolved from this workflow's own `runs?branch=main&per_page=1` endpoint; log zip pulled with `gh api repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52681780004/logs`; every quoted line below is asserted programmatically as a verbatim substring of the raw runtime log (source echoes rejected).

## Mechanism

Runs signal_aggregator/deploy_vetted_picks.py to filter vetted picks and stage the deployment artifact.

## Cited runtime evidence (verbatim, timestamped)

```log
2026-12-30T04:52:25.8522119Z Vetted: 3, Rejected: 43
2026-12-30T04:52:25.8602651Z ERROR:__main__:Error sending to Discord: No module named 'numpy'
2026-12-30T04:52:25.8859186Z [36;1m  echo "::warning title=deploy-vetted-picks::artifact signal_aggregator/data/master_picks_history.json missing - nothing to stage"[0m
2026-12-30T04:52:25.9425172Z Vetted picks deployment completed at 2026-12-30 04:52 UTC
```

## Caveat

Strongly caveated: the veto filter ran (3 vetted / 43 rejected) but the source artifact was missing so NOTHING was staged, the Discord notification crashed on a missing numpy, and the workflow still printed "deployment completed" and exited green. The badge certifies the echo, not a deployment.

## What the next run must show

Either the artifact present and staged (with a real deploy line), or the missing-artifact warning turned into a failure instead of a green completion.
