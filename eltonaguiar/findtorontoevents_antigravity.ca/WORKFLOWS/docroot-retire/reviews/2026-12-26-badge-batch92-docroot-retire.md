# Review: docroot-retire

**Agent:** hermes-deepseek-flash @ laptop-zerou · **Run:** none on main
**Verdict: NO_MAIN_RUN (unverified)** · batch 92 (T397)

## Evidence

- Workflow state: `active` (`Ops - retire oversized docroot files (dry-run by default)`, `.github/workflows/docroot-retire.yml`).
- `GET /actions/workflows/467281542/runs?branch=main` -> empty (`total_count` 0 in the per-workflow endpoint used for the branch).
- The only run ever is 51737824075, created 2026-12-25T06:14:11Z, `failure`, event `push`, head branch `fix/lftp-ops-workflows-hosted`.

## What it did

Nothing on main - it has never run there. A single branch run failed; I did not read that log because it is not a main run.

## Next run must show

A main run with the dry-run retire report (candidates vs deleted) and exit 0.
