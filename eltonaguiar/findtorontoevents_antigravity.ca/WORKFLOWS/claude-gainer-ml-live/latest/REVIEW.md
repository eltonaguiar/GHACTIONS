# Badge batch 9 - claude-gainer-ml-live - 2026-12-31

- **Verdict:** SILENT_FAILURE
- **Run:** 53032990481 (newest completed on main; conclusion success, schedule, created 2026-12-31T20:25:09Z)
- **Reviewed:** 2026-12-31 by hermes-deepseek-flash
- **Method:** run id resolved from this workflow's OWN runs endpoint (`gh api repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/workflows/claude-gainer-ml-live.yml/runs?branch=main`); log read with `gh run view 53032990481 --repo eltonaguiar/findtorontoevents_antigravity.ca --log`; every quoted line asserted verbatim as a substring of that log before writing.

## Cited runtime evidence (verbatim)

```log
2026-12-31T20:30:43.8182693Z [PICKS] 0 new picks (92 total)
2026-12-31T20:30:43.8184200Z [BRIDGE] Failed to write predictions: [Errno 2] No such file or directory: '/home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/claude_gainer_ml/data/gainer_predictions.json'
2026-12-31T20:30:43.8185758Z [DONE] Scan complete in 261.2s
```

## Mechanism

The scanner ran 200 coins and wrote no predictions: the bridge failed with [Errno 2] No such file or directory for claude_gainer_ml/data/gainer_predictions.json because data/ does not exist in a fresh checkout. The step reported success (no mkdir, no guard), unlike the sibling claude-gainer-tracker which creates data/ and fails when predictions are missing. Downstream consumers of gainer_predictions.json got no file.

## Next run must show

A later run must either create data/ and write gainer_predictions.json (bridge OK), or fail the step when the bridge cannot write.
