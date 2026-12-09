# monthly-calibrator-refit — SILENT_FAILURE

**Run:** 46601399642 (schedule, 2026-12-01T07:49:09Z)
**Evidence:** gx10 retained log archive (redacted summary — no raw secrets committed)
**Verdict:** Green run hit FileNotFoundError on gitignored audit_dashboard/data/dashboard_data.json and masked exit via '|| echo WARNING'.
**Cause:** Workflow omitted fetching gitignored dashboard_data.json and swallowed refit failure in pipe without pipefail.
**Fix:** Branch fix/gha-extracted-logs-wave5-20261208 (9396c00b347)
**Re-verify:** Post-merge run fetches dashboard_data.json and completes isotonic calibrator refit with set -o pipefail.

## Log evidence

```
Run 46601399642 (extracted from 0_refit-calibrators.txt, 29,433 B): "FileNotFoundError: [Errno 2] No such file or directory: '.../audit_dashboard/data/dashboard_data.json'"
```

## Side effects observed

- [ ] verified post-merge validation run (pending merge of linked fix PR)
