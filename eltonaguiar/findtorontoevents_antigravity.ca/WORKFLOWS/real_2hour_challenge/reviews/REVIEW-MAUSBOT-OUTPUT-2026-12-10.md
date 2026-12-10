# real_2hour_challenge: output-quality review, 2026-12-10

**Verdict: misleading winner in a successful historical run; currently disabled manually.**
This is a review, not a workflow fix. The previous GREEN_VERIFIED review checked
for failure markers but did not establish that the published winner was meaningful.

## Latest workflow and run metadata

- Workflow: `283086438`, `.github/workflows/real_2hour_challenge.yml`; manual
  dispatch only; GitHub API state `disabled_manually`, updated
  `2026-12-09T03:58:28Z`. The tracker calls it `ACTIVE_WORK`, which is stale
  with respect to the API state.
- Latest run [48223425766](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48223425766),
  commit `208fa549b10c32d57b792263f9d26718ed9f62d8`, was cancelled
  2026-12-09 03:50 UTC. Job `148029075464` started at 03:46:38 and ended at
  03:50:07 UTC; its challenge step was cancelled and Save Results skipped.
  The reason for cancellation is not established.
- Earlier run [45783347665](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/45783347665),
  commit `cb8f05bb750d63e6de2abc645c7670b317edfbbb`, succeeded after
  121 minutes 21 seconds (job `139783935371`, 08:28:01-10:29:22 UTC,
  2026-11-26).

## Evidence and findings

The existing [archived job log](../../../runs/real_2hour_challenge/logs/45783347665_139783935371.log.gz)
has 1,088 uncompressed lines. Lines 283-849 contain 219 instances of the
Binance futures endpoint returning HTTP 451. A fallback may have worked; these
messages alone do not prove all market data was unavailable or explain the
zero trades.

At lines 994-1007 the run declares `News_Scalping_AAPL` the winner, although
all four strategies have $0 P&L and zero trades. Lines 1009 and 1054 report
the results saved and pushed. This is a false winner, not proof that the run
failed to execute. The historical [script](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/cb8f05bb750d63e6de2abc645c7670b317edfbbb/real_2hour_challenge.py#L294-L318)
sorts by P&L and unconditionally selects the first entry; the same logic
remains in [current main](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/main/real_2hour_challenge.py#L294-L318).
Its strategy labels include AAPL and SPY despite the script describing BTC,
ETH and SOL inputs; this is misleading labelling, not evidence that equities
were traded.

The [current workflow](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/main/.github/workflows/real_2hour_challenge.yml#L61-L74)
also masks `git add` failures and treats a failed commit as "No changes",
potentially hiding a publication failure. That risk is source-based; it was
not observed in the successful historical run.

## Actionable fixes

1. Report ties or insufficient activity instead of an unconditional winner;
   include trade counts and market-data/funding-source availability.
2. Record fallback success separately from 451 failures, fail or flag a run
   whose required data coverage is inadequate, and correct the strategy labels.
3. Distinguish an empty diff from failed staging or commit; propagate actual
   publication errors. Consider pip caching if this disabled manual workflow
   is re-enabled, after measuring setup time.

No workflow code was changed, no workflow was enabled, and no new run was
started. Zero trades alone do not establish that the price feed was unavailable.
