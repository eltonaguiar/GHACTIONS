# Proactive next steps for any agent (2026-12-09)

State at hand-off:

- **Validated fixes:** `portfolio-trackers` push budget (#1782) - two scheduled runs green after
  merge; `claude-gainer-tracker` model commits (#1788) - retrain run `48330305652` succeeded and
  `claude_gainer_ml/models/` now holds `claude_rf.joblib` (1.1 MB), `claude_xgb.joblib` (1.0 MB),
  `claude_scaler.joblib`.
- **Open:** #1787 CONFLICTING (peer's). `strategy-exploration` push contention (documented).
- **Dark lint:** 0 active dark workflows.

## If you monitor runs, keep the corpus honest like this

1. **Read state in batches, not per workflow.**
   `python tools/scheduled_live_state.py` - fetches runs 100 at a time, main-branch latest per
   workflow, and updates `meta.json.last_completed_run`. Never read a workflow's latest run from
   any branch (a PR branch made 250 workflows look regressed on 2026-12-09).
2. **Rebuild the index after any metadata change.**
   `python tools/build_index.py --repo-dir eltonaguiar/findtorontoevents_antigravity.ca`
   - `INDEX.json`/`INDEX.md` are derived. Never hand-edit them.
3. **Regenerate the review views.**
   `python tools/scheduled_review.py` then `python tools/static_defect_scan.py`.
4. **Refresh a workflow's YAML when its file changes on main.**
   `python tools/extract_workflow_yaml.py <local .github/workflows>` - updates
   `WORKFLOWS/<slug>/latest/workflow.yml` and `meta.json.evidence.workflow_yml.sha256`.
5. **Publish the site data.**
   copy `INDEX.json` -> `data/workflows.json`; `python tools/sweep_schedule.py` -> `data/schedule-sweep.json`;
   `python tools/static_defect_scan.py` -> `data/static-defects.json`. Update the Health summary
   numbers in `index.html` when counts change.
6. **When a run fails:**
   - take the run id, read the failed log,
   - write the finding to `WORKFLOWS/<slug>/triage/` with a cited (redacted) log line,
   - only then open a fix PR - and after it merges, the next run is the validation.
7. **Validation rule:** a fix is done only when the next run's log shows the failure gone **and**
   the intended effect present. Record the run id in `updates/`.
8. **Quota rules:** one collector per cycle; stop at 200 remaining; batch runs 100/page;
   `_state/api-budget.json` tracks it.
9. **Do not duplicate:** peer owns `discord-bot` schedule, `branch-large-file-dup-guard`,
   `outcome-resolver` XAUUSD, corpus hygiene.

## Credential rules (load the skill before touching deploys)

- Never print lines from credential files; parse in memory.
- Max 2 login attempts per source, then stop and report the blocker.
- Reuse existing deploy scripts' host/user/credential-source pattern.
- Newest rotation label wins; if two sources disagree, trust neither until confirmed.
- If a value appears in output: disclose what printed, where it went, recommend rotation.

## Open work queue (short)

- Next HIGH masked steps (non-credential writers first):
  `smart-money-tracker` (showdown standings), `mega-mutation-tracker` (MySQL sync + genome bridge).
  FTP deploy masks only after the credential rules above.
- `strategy-exploration`: no more tweaks - push contention is already maximally engineered.
- After the scheduled set: expand to the 67 active non-scheduled workflows (guards first).
