# 2026-12-10T07:35Z — Q6 reported 163 orphans; 78 had a reader. And what the cadence actually costs.

## Correction: the published "163 orphan artifacts" was 47% too high

Q6 built `produced`/`consumed` only from parsed workflow YAML, so anything the **dashboard fetches at runtime** counted as
orphaned. Measured: `audit3_ledger.json` and `denominator.json` were flagged while `audit_dashboard/audit3.html` loads
both through `fetch()`.

| | before | after |
|---|---|---|
| Q6 findings | 163 | **85** |
| aggregate score | 98.3 | **98.9** |
| blocking | 0 | 0 |

**78 false positives**: 77 artifacts a page loads, plus the token `-strategy-scorecard.md` created by splitting
`> "updates/${DATE}-strategy-scorecard.md"` inside `${...}` — a path never begins with `-`.

Two traps inside the fix, both of which made the rule a no-op that still looked like it ran:

- **bare `git` is unsafe on this host** — it resolves to the WindowsApps alias and dies with
  `PermissionError [WinError 5]` once `cwd=` is set; the exception was swallowed. The helper now prefers `$GIT_BIN`, then
  `/usr/bin/git`, then `C:\Program Files\Git\cmd\git.exe`.
- **`token.startswith("-")` is a flag, not an artifact.**

Verified on `main` (`9fcce486de3`): self-test 0, Q6 85, blocking 0, score 98.9. Three pins added; Q6 still fires on its own
bad fixture.

## What is still orphaned, and is

| artifact | producer | cadence | reader |
|---|---|---|---|
| `REAL_CHALLENGE_RESULTS.json` | `2hour_challenge`, `real_2hour_challenge` | `5 12 * * 1-5` | none (only its own script and docs mention it) |
| `REAL_CHALLENGE_FINAL.md` | same | same | none |
| `SIDECAR_STATUS.md` | Sidecar Status Markdown Update | weekly | none |
| `SOCIAL_TRADER_REPORT.md` | Social Media Algo Trader Investigation | weekly | none |
| `GHACTIONS_LIVE/gha_quality.json` | this framework | on demand | agents (not a repo reader) |

These are "leave but know it" items: low cadence, low cost, output nobody reads. The honest action for
`2hour_challenge` is to wire it to a page or retire it — a human call, not an edit an agent should make silently.

## Frequency: what the crons ask for

Measured from the tree on 2026-12-10 (crons parsed from every `.yml` on `main`, no API):

- **336** workflows carry a `schedule` trigger.
- Together they ask **3,238 runs/day** (expected from cron expressions, not delivered).

| asked | workflow | crons |
|---|---|---|
| 56.0/day | Meme Coin Scanner v2 | `7 * * * *`, `28 */3 * * *`, `29 * * * *` |
| 49.0/day | Crypto Signal Engine | `39,9 * * * *`, `40 2 * * *` |
| 48.0/day | crypto intraday sim | `7,37 * * * *` |
| 48.0/day | Winner Pattern Precursor Scanner | `22,52 * * * *` |
| 48.0/day | Sustained Gainer Confluence Scanner | `25,55 * * * *` |
| 48.0/day | Regime Terminal — HMM Live Scanner | `36,6 * * * *` |
| 48.0/day | Rapid Fire — NOW Scanner | `34,4 * * * *` |
| 48.0/day | QUAN ENGINE — Live Autonomous Scanner | `43,13 * * * *` |
| 48.0/day | Polymarket Prediction Market Signals | `2,32 * * * *` |
| 48.0/day | MOMENTUM CATCHER | `42,12 * * * *` |
| 48.0/day | Deploy Rise of the Claw Dashboard | `49,2 * * * *` |
| 48.0/day | Cross-System Signal Aggregator | `31,1 * * * *` |

**Half-hourly is the house style** — 16 workflows sit at ~48/day.

## The names do not describe the work

`Deploy Rise of the Claw Dashboard` reads like a static upload. Its steps are `Run Live Trading Pipeline`, `Run Signal
Tracker (TP/SL validation)`, `Run Health Checks`, `Send FreshPicks`, `Push KIMI picks to Audit Trail`. Measured
delivery: **49 runs in 23.7 h, 47 success, 2 failure**. TP/SL validation every 30 minutes is load-bearing — a missed
cycle is a late fill, the same argument that kept `realtime-challenge` at 96/day.

**So "reduce the most frequent jobs" cannot be answered from the cron or the name.** The only reliable test is what the
run does and whether its output is read — which is why the Q6 correction above matters more than the frequency table: it
is the filter that separates "busy and useful" from "busy and idle".

Applying that filter (every written artifact unread AND high cadence) leaves **6 workflows totalling 52 runs/day**, and
most of those were the same client-side false positive this cycle removed. There is no large frequency win hiding in the
schedule; the waste is concentrated in a handful of low-cadence workflows whose output nobody reads.
