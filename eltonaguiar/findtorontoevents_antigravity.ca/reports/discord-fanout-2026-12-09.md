# Discord fan-out — deep dive (2026-12-09)

**Claim checked:** "56 workflows touch Discord."
**Measured:** **62** workflow YAMLs contain a case-insensitive `discord` match; **61** have a
functional reference (one is comments-only). So the claim is close, but the number is the wrong
unit — almost all of them are **data producers that also notify**, not Discord-only jobs.

## The breakdown that matters

| Class | Count | Meaning |
|---|---|---|
| Functional Discord reference | **61** | env var, webhook, bot token, or script |
| …and also `git add/commit/safe_push` | **45** | writing trading/data files — **must not be disabled** |
| …`DISCORD_WEBHOOK*` secret | **47** | failure/alert notify steps inside real jobs |
| …`DISCORD_BOT_TOKEN` / discord.py | **6** | bot-style, DM/command jobs |
| …no commit step | **16** | the only plausible disable candidates |
| False positives | 3 | name mention, checklist text, template placeholder |

**Conclusion:** disabling "56 Discord workflows" would break roughly 45 data pipelines. The
correct unit is **the Discord step inside each workflow**, not the workflow.

## The 16 without a commit step — what they actually do

| Workflow | What else it does | Verdict |
|---|---|---|
| `discord-bot` | bot only; manual `!spam-picks` / `!update` | **DISABLED** |
| `discord-heartbeat` | posts only, `contents: read` | **DISABLED** |
| `discord-token-selftest` | manual token check | **DISABLED** |
| `discord_status` | dry run, webhook commented out | **DISABLED** |
| `picks_dispatch` | runs `send_top_picks_now.py` only | **PURE DISCORD** — safe to disable |
| `master-picks-health` | runs `send_health_score.py` only | **PURE DISCORD** — safe to disable |
| `send-accountability-reminders` | curl DMs only, no DB | **PURE DISCORD** — safe to disable |
| `closed-picks-command` | manual; reads picks, posts | manual-only — low risk, review |
| `clear-channel-command` | manual Discord admin | manual-only — keep for ops or disable |
| `hoffman-tracker` | **MySQL** (`strategy_health.hoffman_tracker`) | **DB side effect — do not disable** |
| `strategy-health-report` | **MySQL** + `discord_report` | **DB side effect — do not disable** |
| `ml-health-monitor` | `scripts/ml_system_health.py` (state unknown) | **verify before touching** |
| `deploy-battleground-ftp` | **FTP deploy** + failure notify | **deploy — do not disable** |
| `deploy-competition-to-site` | name appears in a dispatch list only | **false positive** |
| `secret-rotation-reminder` | webhook name in a checklist only | **false positive** |
| `_dynamic-runner-template` | empty env placeholder | **template — not runnable** |

## The 45 with commits (sample of the highest-run)

`deploy-riseoftheclaw` (393), `signal-engine` (388), `quan-engine-live` (384),
`cross-aggregator` (379), `momentum-catcher` (379), `now-scanner` (378),
`master-automation-scheduler` (249), `deploy-battleground-ftp` (228),
`signal-recorder` (202), `baby-strat-forward-paper` (199), `coinglass-scanner` (197),
`forward-tracking-v2` (194), `hourly-master-picks` (192, already split),
`conviction-picks` (192, already split), `alpha-engine-live` (106).

Each of these should get the same treatment as #1718/#1719: **keep the data/commit path, remove
the notify step** — one PR per workflow, or a shared helper that no-ops when the webhook is unset.

## Recommended policy

1. **Never disable a workflow because it contains the word Discord.** Disable the *delivery step*.
2. Phase the work by run count: 45 data producers, highest-run first.
3. The 3 verified pure-Discord jobs can be disabled now; the 4 manual/admin ones are a judgment call.
4. Never touch the 4 with DB/deploy side effects without reading the script first.

## Immediate actions

- Disable `picks_dispatch`, `master-picks-health`, `send-accountability-reminders` (verified pure).
- Leave `hoffman-tracker`, `strategy-health-report`, `ml-health-monitor`, `closed-picks-command` for per-workflow review.
- Open a tracking TODO for the 45 notify steps, ordered by run count.
