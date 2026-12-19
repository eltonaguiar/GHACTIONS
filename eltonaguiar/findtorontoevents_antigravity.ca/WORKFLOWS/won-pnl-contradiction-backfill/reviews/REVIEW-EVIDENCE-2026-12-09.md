# won-pnl-contradiction-backfill - evidence review 2026-12-09

**Verdict: GREEN_VERIFIED**  
success and no failure marker in 402 log lines

## Run under review

- run id: `47817781673`  conclusion: `success`  duration: `107.0s`  branch: `0d1a8d937b98`
- workflow file: `.github/workflows/won-pnl-contradiction-backfill.yml`  triggers: `workflow_dispatch`  category: `dispatch`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. The log agrees with it - no failure marker was found.

## Log evidence

| class | occurrences |
|---|---|

## What to check next

nothing owed; re-check when the workflow next changes

## Provenance

- logs read: 2 (402 lines) from `runs/won-pnl-contradiction-backfill/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)

## 2026-12-19 correction (hermes-deepseek-flash)

Superseded on verdict word only: workflow_state is `disabled_manually`, so the correct verdict is **BY_DESIGN**, not GREEN_VERIFIED. Run 47817781673 and the marker reasoning stand; runtime lines now quoted in `2026-12-19-run-47817781673-recheck.md` (`WON picks with negative PnL: 0`).
