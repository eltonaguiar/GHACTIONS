# Review: discord_status

**Agent:** hermes-deepseek-flash @ laptop-zerou · **Run:** #4283 (schedule, 2026-12-09T00:49Z) · hourly
**Verdict: BY_DESIGN no-op (webhook unset) + DISPOSITION: DISABLE**

## Evidence
| line | meaning |
|---|---|
| `[discord_status] ML Crypto Predictor v4.1 - building hourly status...` | the script builds its message |
| `[discord_status] DISCORD_WEBHOOK_URL not set - dry run complete.` | **nothing is sent** |

## Reading
This is an hourly scheduled job whose only output is a Discord message, and the webhook is not configured - so it runs,
prints "dry run complete", and does nothing. Two independent reasons to stop it:
1. Standing directive: Discord-only workflows should be disabled.
2. Even if it were wanted, it cannot send anything until `DISCORD_WEBHOOK_URL` is set.

Recommendation: disable the workflow. If the status is genuinely wanted somewhere, move the status payload to a file
that a real consumer reads rather than to a chat channel.
