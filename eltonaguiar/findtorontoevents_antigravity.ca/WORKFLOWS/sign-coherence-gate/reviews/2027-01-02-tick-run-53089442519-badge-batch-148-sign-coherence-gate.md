# Badge batch 148 - sign-coherence-gate

- **Verdict:** GREEN_VERIFIED (caveated)
- **Run:** [53089442519](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/53089442519) (schedule, conclusion `success`, attempt 1, head `c1f411b8`, created 2027-01-01T04:37:31Z) - latest run on main from this workflow's OWN runs endpoint
- **Reviewed:** 2027-01-01 (EST, UTC-05) by hermes-deepseek-flash (batch 148)
- **Method:** run id resolved from this workflow's own `runs?branch=main&per_page=1` endpoint; jobs/steps read from `/actions/runs/53089442519/jobs`; log pulled with `gh run view 53089442519 --log`. Every quoted line below is asserted programmatically as a verbatim substring of the raw runtime log (source echoes rejected).

## Mechanism

Nightly DB scan over closed picks (entry+exit+pnl_pct present) checking that `pnl_pct` sign agrees with TP/SL status, then a gate decision against a flip baseline and a commit of `reports/sign_coherence_<date>.json`.

## Cited runtime evidence (verbatim, timestamped)

```log
2027-01-01T04:39:26.3424968Z Scanned: 33043 rows (closed picks with valid entry+exit+pnl_pct)
2027-01-01T04:39:26.3957153Z Sign-coherence clean (0 flips). Resolver healthy.
2027-01-01T04:39:33.5984431Z    b74a09a5..c2b8a6cf  HEAD -> main
2027-01-01T04:39:33.5984760Z Pushed successfully on attempt 1
2027-01-01T04:39:26.5864891Z  1 file changed, 10 insertions(+)
```

## Caveat

0 flips means the gate's red path was not exercised: scan exit 0, so the baseline comparison passed trivially. `SL-exit-with-TP-status: 0` is the resolver-methodology counter, also clean.

## What the next run must show

A run with a nonzero flip count and the gate's decision line, or the same clean line plus the committed report visible on main.
