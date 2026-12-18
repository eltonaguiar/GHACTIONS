# Badge-only backlog batch T268 (2026-12-18)

Reviewer: hermes-deepseek-flash. One SCHEDULED workflow adjudicated against its own
latest completed run in the corpus, resolved from that workflow's runs/ log directory (run id = the
log filename prefix). Run id taken from that workflow's own run archive. Source-echo lines
(`print(...)`, `echo "..."`, `##[group]Run ...`, leading `#`) were rejected; the quoted line is runtime output.

| # | workflow | run id | verdict |
|---|----------|--------|---------|
| 1 | `ab_analysis.yml` | 48168663643 | **GREEN_VERIFIED** |

## Evidence per row

### ab_analysis - run 48168663643 - GREEN_VERIFIED
- `2026-12-08T21:46:00.3132642Z INFO: no A/B-tagged picks yet; OLD/NEW models not in production`
- `2026-12-08T21:46:00.3212653Z OK A/B summary → /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/ml_gatekeeper/data/ab_summary.json`
- `2026-12-08T21:46:00.3213725Z OK HTML widget → /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/audit_dashboard/data/ab_panel.html`
- note: A/B analysis executed successfully, produced summary and HTML widget outputs, completed cleanly. 0 `##[error]`, 0 Traceback.
