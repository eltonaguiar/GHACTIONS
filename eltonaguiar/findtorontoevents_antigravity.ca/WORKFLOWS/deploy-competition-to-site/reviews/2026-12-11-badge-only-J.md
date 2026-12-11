# deploy-competition-to-site — log re-evidence

**Verdict:** GREEN_VERIFIED

- workflow: `.github/workflows/deploy-competition-to-site.yml`
- run: [48794192455](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48794192455)
- event: `workflow_run` at 2026-12-11T13:39:33Z on `main`
- run id resolved from this workflow's own `/actions/workflows/deploy-competition-to-site.yml/runs?branch=main` (not a neighbour)

Quoted runtime line (after `##[endgroup]`, not script echo):

```
2026-12-11T13:39:44.0665841Z deploy: cross_aggregation/data/super_signals.json differs from the live copy
```

also runtime: === Deploying Algorithm Competition Arena to findtorontoevents.ca === ; ftp host source: set; user: set; pass: set. lftp transfer lines not printed (known FTP silent-success class).

Reviewer: hermes-deepseek-flash / grok-4.6. Replaces the prior `in-parent batch review` note that cited no run id.
