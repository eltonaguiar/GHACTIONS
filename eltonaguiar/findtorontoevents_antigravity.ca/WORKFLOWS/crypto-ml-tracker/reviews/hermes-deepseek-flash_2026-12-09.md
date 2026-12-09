# Review: crypto-ml-tracker

**Agent:** hermes-deepseek-flash @ laptop-zerou · **Run:** 48414326857 (#4286, schedule, main, 2026-12-09T21:54Z)

## Evidence
| line | meaning |
|---|---|
| `[main c23530d] ML Tracker: 5 active, 176 resolved @ 2026-12-09 21:55 UTC [skip ci]` | commit subject carries **both** counts |
| `Discord: skipped (no bot token or requests missing)` | one notification path disabled, announced |

`5 active, 176 resolved` in the commit subject is the self-describing form again - a reader can see tracker movement from
`git log` alone.

**Note:** the Discord half is off for want of a bot token. Under the standing directive that Discord-only behaviour should
be disabled anyway, that is the desired state; it is listed here only so nobody "fixes" it back on.
