# `SEC EDGAR`: the conviction check read a key the endpoint does not return

## Two defects in four lines

```yaml
- name: Check conviction picks (multi-fund overlap)
  continue-on-error: true
  run: |
    RESULT=$(curl -s .../sec_edgar.php?action=conviction_picks) || true
    echo "$RESULT" | python3 -c "
    if d.get('ok'):
        picks = d.get('picks', [])          # endpoint returns 'conviction_picks'
        print(f'  Multi-fund overlap stocks: {len(picks)}')
    " || echo "Conviction: $RESULT"
```

1. **Wrong key.** The endpoint returns `conviction_picks` (with `count` and `filing_quarter`). The step read `picks`,
   always absent - so it printed **0** whatever the API held, and the `for p in picks[:5]` loop never ran.
2. **Three masks and no else branch.** `continue-on-error`, `|| true` on the curl, `|| echo` on the pipeline; `ok:false`
   printed nothing and exited 0.

## Measured live, 2026-12-10

```
HTTP 200  ok=True  filing_quarter=Q3-2026  count=0  conviction_picks=[]
```

The zero is **real**. Until this change it was also indistinguishable from a wrong-field read.

## Fix

- reads `conviction_picks` with a `picks` fallback for older responses
- prints the `filing_quarter` next to the count
- **empty -> `::warning`** naming the quarter: an empty quarter is a data condition, not a failed step, and a red weekly
  build for it would be noise
- `ok:false` -> `::error` + exit 1; non-JSON -> `::error` + exit 1
- all three masks removed

## Verified

Stubbed `curl`, six shapes: 2 picks -> 0 (`Multi-fund overlap stocks: 2`); 0 picks -> 0 + `::warning`; legacy `picks`
array -> 0 (`… : 1`); `ok:false` -> **1**; `<html>502</html>` -> **1**; empty body -> **1**.

On `main`, run **`48482854985`** (success):

```
Quarter: Q3-2026  Multi-fund overlap stocks: 0
##[warning]the endpoint returned ok=true with 0 multi-fund picks for the quarter - the 13F overlap produced nothing
```

## The financial reading

The multi-fund-overlap screen - the one signal in this workflow that is supposed to surface stocks held by several funds
at once - is producing **no conviction picks for Q3-2026**. `count: 0` from the API, `0` printed by the step, and now a
warning that says so on every run. Whatever consensus threshold is configured, nothing has cleared it.

## Corpus effect

| | before | after |
|---|---|---|
| Q7 findings | 4 | **3** |
| blocking violations | 11 | **10** |
| aggregate score | 97.9 | **97.9** |

## Remaining Q7 (3)

Three gate-shaped steps still carry a swallow; the list is available from
`python3 tools/gha_quality_framework.py --json` (Q7 findings) rather than transcribed here.

## Still open

`Meta-Strategy Permutation Engine`'s full pipeline has not been observed running. At 05:55Z the `05:56Z` fire had not
happened; GitHub's cron delay typically pushes the run 20-40 min past the scheduled minute.
