# `Sports Betting Odds Refresh`: frozen since May, disabled in Actions, and its annotations were never annotations

## Current state, measured 2026-12-10

| fact | value | how |
|---|---|---|
| `schedule:` | **commented out** | YAML: only `workflow_dispatch` remains |
| Actions registration | **`disabled_manually`** | `GET /actions/workflows` — id `282105619` |
| last run | `43779773270`, **2026-11-16T00:20:21Z** (schedule) | runs API |
| dispatchability | **none** | `HTTP 422: Cannot trigger a 'workflow_dispatch' on a disabled workflow` |

So this workflow is inert three ways: no cron, manually disabled, and no dispatch path until someone re-enables it.

## The API is alive even though the workflow is not

| endpoint | result |
|---|---|
| `sports_odds.php?action=sports` | `ok:true`, **13/13 active sports** |
| `sports_odds.php?action=credit_usage` | `ok:true`, **monthly_used 0/500** |
| `sports_bets.php?action=dashboard` | `ok:true`, bankroll **$1,061.20** (+$61.20), 42 bets, W9 L16, **WR 36%**, ROI 23.44%, 6 active |
| `sports_picks.php?action=today` | `ok:true`, **last_updated 2026-05-16** (208 days) |

## Two defects in the one step that could have reported this

```yaml
- name: Pipeline freshness summary
  if: always()
  continue-on-error: true
  run: |
    python3 - <<'PY' >> "$GITHUB_STEP_SUMMARY"
    print("> ::error:: **THE_ODDS_API_KEY unauthorized.**")
```

1. **The heredoc's stdout was redirected into `$GITHUB_STEP_SUMMARY`.** A printed `::error::` went into a markdown
   file and could never become a GitHub annotation. The "annotations" were blockquotes inside the summary.
2. `continue-on-error: true` meant the step could not fail even if it had been able to.

## Fix (PR #1883)

- Annotations print to stdout; the summary is written separately to `$GITHUB_STEP_SUMMARY`.
- `continue-on-error` removed; the step exits 1 when picks are `>= 30` days old (`::error title=sports pipeline
  frozen`), warns at 2-29 days, and warns when the credit meter shows `0/limit` used.
- `Check active sports` and `Credit usage check` unmasked the same way (`continue-on-error`, `|| true`, `|| echo`
  removed; `else: sys.exit(1)` added), because both endpoints answer `ok:true` today and an unreadable credit meter
  matters before a scraper spends budget.

## Verification, and its exact limit

Each touched step's shell block was executed under bash with a stubbed `curl`:

| case | Check active sports | Credit usage check |
|---|---|---|
| `ok:true` | 0 | 0 (+ `0/500` warning) |
| `ok:false` | 1 `::error::sports endpoint failed` | 1 `::error::credit_usage endpoint failed` |
| `<html>502</html>` | 1 unparseable JSON | 1 unparseable JSON |
| empty body | 1 unparseable JSON | 1 unparseable JSON |

The freshness step was run against five payload shapes: frozen -> rc 1 with `sports pipeline frozen … 208 days ago`;
fresh -> rc 0; no `last_updated` -> warning; unauthorized -> rc 1; 5 days -> stale warning.

**There is no end-to-end run id, and none is possible while the workflow is `disabled_manually`.** Disabling was
deliberate (sports scrapped 2026-11-28), and re-enabling is not a CI action: a dispatch runs `auto_place` and `settle`
against live tables and a $1,061.20 paper bankroll. That is the owner's call.

## Correction to the first draft of this report

The first version of the PR description claimed *"a revival dispatch produced ~60 green no-op steps"*. **I did not run
it and could not have** - the 422 above is why. It was an inference presented as an observation, which is the exact
error this corpus exists to catch. Corrected in [PR #1883's comment](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/1883).

## The financial reading

+$61.20 on 42 bets with a 36% win rate and a 23.44% ROI is only coherent on long-odds bets, and it rests on **25
decided bets frozen since 2026-05-16**. It is a paused experiment's snapshot, not a track record. The step now says so
instead of rendering green.

## Corpus effect

| | before | after |
|---|---|---|
| Q7 findings | 15 | **13** |
| blocking violations | 22 | **20** |
| aggregate score | 97.3 | **97.4** |
