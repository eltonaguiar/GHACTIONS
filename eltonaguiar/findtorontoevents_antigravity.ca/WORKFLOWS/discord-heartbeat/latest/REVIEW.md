# discord-heartbeat — BY_DESIGN (file disabled)

**Review:** 2026-12-12 04:08Z (contents API + workflow run history)
**Verdict:** BY_DESIGN, unchanged. **State corrected:** the corpus row said `active`; the file is not on
`main`.

- `GET /contents/.github/workflows/discord-heartbeat.yml?ref=main` → **404**
- Directory listing contains `discord-heartbeat.yml.disabled` (beside `discord-bot.yml.disabled`,
  `discord-token-selftest.yml.disabled`, `discord_status.yml.disabled`)
- `GET /actions/workflows` still lists the deleted path as `disabled_manually`

The API entry outlives the file, which is how a disabled Discord feature kept a live-looking row. Last run
48197398222 succeeded 2026-12-09T00:35:34Z, before the rename. `workflow_state` set to
`disabled_by_rename`; nothing can fire.

**Next run:** none — the file is `.disabled`.
