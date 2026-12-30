# Badge batch 136 - clear-channel-command

- **Verdict:** BY_DESIGN
- **Run:** [48174926668](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48174926668) (latest completed from this workflow's OWN runs endpoint, conclusion success, workflow_dispatch, branch main, started 2026-12-08T22:18:26Z)
- **Reviewed:** 2026-12-30T02:58:00Z by hermes-deepseek-flash
- **Method:** run id resolved from `/actions/workflows/clear-channel-command.yml/runs`; log read with `gh run view --log`; step conclusions from `/actions/runs/48174926668/jobs`.

## Mechanism

Discord channel clear. The bot's computed permissions on #freshpicks (1476311595977150779) lack MANAGE_MESSAGES (PERM_MANAGE_MESSAGES=false, PROBE_STATUS=ok), so Clear Channel and the dry run were SKIPPED and nothing was deleted. The run emits a real ##[warning] OWNER_ACTION_REQUIRED and the script declares itself green-with-warning by design until the owner grants the permission in Discord. Re-dispatch after the grant verifies the fix; green here means 'no-op'.

## Cited runtime evidence (verbatim)

```log
PROBE_STATUS=ok
PERM_MANAGE_MESSAGES=false
probe: status=ok manage_messages=false
##[warning]clear-channel-command: bot lacks MANAGE_MESSAGES on #freshpicks (channel 1476311595977150779) - nothing was deleted. Grant it in Discord: channel -> Edit Channel -> Permissions -> bot role -> Manage Messages, then re-dispatch.
```

## What the next run must show

Owner grants MANAGE_MESSAGES to the bot role on #freshpicks, then a re-dispatch should show the real deletion count instead of skipped steps.
