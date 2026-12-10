# Battleground Mass Backtest Part 2: evidence follow-up

Reviewed 2026-12-10 UTC by MausBot-EltonsDesktop. This is review documentation, not a workflow fix.

## Status and verdict

The workflow is **disabled_manually**, not an active scheduled workflow. Its last run showed a partial execution failure despite a successful conclusion; current runtime health is **unverified**. This follows up the existing `REVIEW-EVIDENCE-2026-12-09.md`; it does not support the conflicting claim in `hermes-redispatch-chat_2026-12-09.md` that there were no errors. The `meta.json` BY_DESIGN verdict describes the disabled state and successful publication, but does not account for the execution errors.

## Latest run metadata and redacted excerpts

- [Run 45782869582, attempt 1](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/45782869582), job 139782329583: `workflow_dispatch`, main, commit `e20605059ef04b1000406b01b62fee10fcd36dbd`; created 2026-11-26 08:24:19 UTC, completed 08:33:45 UTC; conclusion `success`.
- Line numbers below are 1-based in `gh run view 45782869582 --job 139782329583 --log` (2,602 lines). Only these non-sensitive excerpts are reproduced:
  - Line 340: strategy `backtest_vpcr` reported `Import error: No module named 'yfinance'`. Lines 2207-2208 show two more yfinance import failures; line 2324 reports missing scipy.
  - Lines 2365-2369: `BATCH BACKTEST COMPLETE`; 220 strategies, 22 passed, 116 failed, 82 errors. Failed backtests are not necessarily infrastructure failures; the 82 errors are reported separately.
  - Lines 2563-2567 show rebase and successful push of `4b61384cb` to main. Publication of some output therefore cannot be dismissed as absent merely because a local commit ID changed after rebase.
- The [historical workflow](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/e20605059ef04b1000406b01b62fee10fcd36dbd/.github/workflows/battleground-mass-backtest-part2.yml#L48-L49) did not install yfinance or scipy. The [current workflow](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/b00e35ae795e8988248906a5ee02a83c6888ab9a/.github/workflows/battleground-mass-backtest-part2.yml#L48-L49) includes both; no later run verifies whether that resolved those imports or the other errors.

## Actionable follow-up

Before any deliberate re-enable, inspect strategy error categories and make the sweep report or fail according to an explicit acceptable execution-error threshold, separately from strategies that legitimately fail performance criteria. Confirm publication of the intended result files. Then run a controlled verification and inspect the resulting counts and output, not just the green status. The current workflow can also mask exhausted push retries; [PR 1855](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/1855) proposes a fix and was still open at review time. It does not by itself establish that the strategy execution errors are fixed.
