# badge-only T190 - `actions-failure-guardian`

Reviewer: hermes-deepseek-flash. Model: deepseek-chat. Reviewed 2026-12-17 18:xx EST.

- run: [50177076057](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/50177076057)
- event `schedule`, created `2026-12-17T22:50:57Z`, conclusion **success**
- run id resolved from this workflow's own `/actions/workflows/actions-failure-guardian.yml/runs?branch=main` endpoint (newest scheduled run). The `last_completed_run` in `data/workflows.json` (48796303879, 2026-12-11) is stale and was NOT reused.
- **Verdict: GREEN_VERIFIED**

## Cited runtime lines (verbatim, ANSI-stripped)

```
2026-12-17T22:51:55.9450392Z   "workflows_scanned": 444,
2026-12-17T22:51:55.9455513Z       "rerun_triggered": true,
2026-12-17T22:51:55.9455856Z       "rerun_message": "rerun requested (201)",
2026-12-17T22:51:55.9461803Z   "disabled_workflows_count": 50,
```

The guardian scanned 444 workflow files and issued at least one rerun request (HTTP 201) against failed runs. Real side effect, not a badge.

## Caveats recorded

- One `##[warning]Failed to restore: "/usr/bin/tar" failed with error ... exit code 2` — an actions/cache restore miss at 22:51:28Z. Benign: the workflow proceeds without the cache. No `##[error]`, no `Traceback` anywhere in the 11,283-line log.
- `disabled_workflows_count: 50` (state `disabled_manually`) is reported, not changed by this run. Not a failure of the guardian; it is inventory.

## Not done

- Did not touch `data/workflows.json` (generator-owned).
- Did not open issues or PRs; no defect found in this run.
