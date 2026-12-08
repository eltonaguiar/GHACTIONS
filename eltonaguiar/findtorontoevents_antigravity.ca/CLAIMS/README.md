# Claims

One file per workflow: `<slug>.json`. Copy `_templates/CLAIM.json`.

Rules (see DESIGN.md §2):

- **One writer per workflow.** Create the claim before you spend any API quota. Readers
  never need one.
- **Lease, not lock.** Refresh `heartbeat_at` at least every 15 minutes. A claim is stale
  when `now - heartbeat_at > lease_minutes` (45). Anyone may then take it over and must
  record `taken_over_from`.
- **Role matters.** `collector` writes `latest/` evidence (costs quota). `reviewer` writes
  `REVIEW.md` (no quota). A reviewer must never re-pull logs.
- **Done** = set `status: done` and leave the file in place; it is the history.
- **Defect classes too.** If several workflows share one bug (e.g. the `safe_commit_push`
  PR-ref bug hit every PR), claim the class: `CLAIMS/defect-<name>.json`. Four duplicate
  PRs were opened in one day because nobody did.
