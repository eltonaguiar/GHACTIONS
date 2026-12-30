# Badge batch 147 - worldclass-intelligence

- **Verdict:** GREEN_VERIFIED (caveated)
- **Run:** [52511195358](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52511195358) (latest completed success from this workflow's OWN runs endpoint, branch main)
- **Reviewed:** 2026-12-30 by hermes-deepseek-flash (batch 147)
- **Method:** run id resolved from this workflow's own `runs?branch=main&per_page=1` endpoint; log zip pulled with `gh api repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52511195358/logs`; every quoted line below is asserted programmatically as a verbatim substring of the raw runtime log (source echoes rejected).

## Mechanism

Computes macro intelligence, meta-labelling, CUSUM strategy weights and signal bundles (runner-local `./signal_bundles`), then attempts server-side Kelly/alpha-decay updates.

## Cited runtime evidence (verbatim, timestamped)

```log
2026-12-29T11:34:10.9571753Z MACRO INTELLIGENCE COMPLETE
2026-12-29T11:34:12.9079874Z META-LABELING PIPELINE COMPLETE
2026-12-29T11:34:21.9039368Z 2026-12-29 11:34:21 [signal_bundles] INFO: Bundle data saved
2026-12-29T11:34:41.9478169Z ##[notice]written=0 skipped=1
2026-12-29T11:34:41.9469074Z ##[warning]skipping ETH: no contract address configured (placeholder '0x...') - nothing to measure
```

## Caveat

The bundle is written runner-local only (no upload-artifact, no push), so it dies with the runner; Kelly and alpha-decay were skipped because `SM_ADMIN_KEY` is not set; ETH on-chain skipped for a placeholder contract address; several "Model is not converging" messages. Green means "computed and saved locally", not "delivered".

## What the next run must show

A bundle that survives the run (artifact upload or git push) and a Kelly/alpha-decay step that runs instead of skipping on a missing secret.
