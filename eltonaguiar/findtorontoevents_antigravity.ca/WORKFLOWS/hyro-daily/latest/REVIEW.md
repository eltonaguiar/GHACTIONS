# hyro-daily — SILENT_FAILURE

**Run:** 48066859280 (schedule, 2026-12-08T13:05:00Z)
**Evidence:** gx10 retained log archive (redacted summary — no raw secrets committed)
**Verdict:** Green run silently skipped prop_challenge_gate and wrote 0 picks due to No module named 'alpha_engine'.
**Cause:** tools/hyro_filter_from_dashboard.py did not insert WORKSPACE onto sys.path and workflow omitted PYTHONPATH='.'.
**Fix:** https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/1672 (dd91096e884)
**Re-verify:** Post-merge run imports alpha_engine cleanly and executes prop_challenge_gate without skipping.

## Log evidence

```
Run 48066859280: "prop_challenge_gate skipped: No module named 'alpha_engine'" / "0 picks written"
```

## Side effects observed

- [ ] verified post-merge validation run (pending merge of linked fix PR)
