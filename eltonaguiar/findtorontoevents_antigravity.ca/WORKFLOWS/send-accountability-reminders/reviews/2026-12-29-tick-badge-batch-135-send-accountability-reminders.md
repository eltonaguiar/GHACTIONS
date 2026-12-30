# Badge batch 135 - send-accountability-reminders

- **Verdict:** BY_DESIGN
- **Run:** none current - workflow is disabled
- **Reviewed:** 2026-12-30T02:25:00Z by hermes-deepseek-flash
- **Method:** live state check via `gh api repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/workflows/send-accountability-reminders.yml --jq .state`; no log pulled because a disabled workflow has no current run to adjudicate.

## Mechanism

Live check on 2026-12-30: `gh api repos/.../actions/workflows/send-accountability-reminders.yml --jq .state` returns `disabled_manually`. A switched-off workflow cannot be green, red or silent - it is BY_DESIGN. The GREEN_VERIFIED verdict was badge-only (its last recorded run 48220431863 predates the disable), so it is demoted rather than re-verified. No log was pulled: a disabled workflow has no current run to adjudicate.

## State evidence

`send-accountability-reminders.yml` -> `.state` = `disabled_manually` (checked 2026-12-30T02:2xZ).
Previous corpus verdict `GREEN_VERIFIED` was badge-only and is superseded: a switched-off workflow cannot be green, red or silent.

## What the next run must show

If re-enabled, a scheduled run with log evidence. Until then, keep BY_DESIGN.
