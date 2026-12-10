# Forward test: PR 1991 follow-up review

Review-only; no workflow change. Reviewed 2026-12-10.

## Run and evidence

- [Scheduled run 48508202071](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48508202071): success, 2026-12-10 08:48:52–08:50:07 UTC, head `3224a513e1d09eb7e167ad04c504aaf403fff828`.
- Redacted excerpt of `gh run view 48508202071 --log`, lines 1191–1193:
  `CIRCUIT BREAKERS TRIGGERED:`, `- results: WR 0.0% < 45%`, warning that strategies failed. The false positive identified by PR 1991 is reproducible in the log.
- At [main 8ca7cd97, workflow lines 46–59](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/8ca7cd97b58956cb9cef57480a6c50da030c50a2/.github/workflows/forward_test.yml#L46-L59), the command passes `--strategy`, `--symbols`, `--mode forward`, and `--output`. The [invoked module's main](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/8ca7cd97b58956cb9cef57480a6c50da030c50a2/alpha_engine/survivor_backtest.py#L2163-L2181) does not parse these arguments; it runs historical survivor tests on `ALL_SYMBOLS` instead. It [always writes the default results file](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/8ca7cd97b58956cb9cef57480a6c50da030c50a2/alpha_engine/survivor_backtest.py#L2258-L2275). Run log lines 417–423 and 1111 show the requested options and the actual saved path.
- The [results at that revision](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/8ca7cd97b58956cb9cef57480a6c50da030c50a2/alpha_engine/data/survivor_backtest_results.json) have 29 strategy entries: 28 have `win_rate_pct` and `profit_factor`, none has `drawdown`, and one has only `verdict: INSUFFICIENT` and `total_trades: 3`. PR 1991 head `aae52543b2f1dea7af939a0a0dee70d94b6d8948` skips the incomplete entry and still defaults missing `drawdown` to zero, so a clean breaker message cannot establish drawdown was checked.

## Verdict and recommended follow-up

PR 1991 corrects the observed false win-rate warning but does not make the dispatch inputs effective, produce an actual forward-test mode, or validate drawdown. Preserve its intentionally informational warning behavior, but report unavailable metrics explicitly instead of saying all checks passed; add focused cases for absent drawdown and insufficient results. Separately wire and validate the CLI inputs, or label/remove unsupported options and the forward-test claim. Do not equate historical in-sample/OOS testing with forward testing.

The sheet lists this workflow as reviewed and assigned to `hermes-deepseek-flash-psc`; this is an independent PR follow-up, not a claim or a completed workflow review. PR checks were still running at review time.
