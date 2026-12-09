# wsl-runner-manager — RED

**Run:** 48159751220 (workflow_dispatch, 2026-12-08T21:10:00Z)
**Evidence:** gx10 retained log archive (redacted summary — no raw secrets committed)
**Verdict:** Failed in 5s on hosted windows-latest runner (80% historical failure rate across 5 runs).
**Cause:** manage-runner job executed 'wsl -l -v' on windows-latest without checking if WSL/distro is installed.
**Fix:** https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/1670 (f21dbb3912d)
**Re-verify:** Post-merge run on windows-latest emits warning and exits 0 cleanly (matching check-status).

## Log evidence

```
Run 48159751220 job 147808778834: failed in 5s, exit code 1; usage CSV shows 80.00% failure rate (5 runs).
```

## Side effects observed

- [ ] verified post-merge validation run (pending merge of linked fix PR)
