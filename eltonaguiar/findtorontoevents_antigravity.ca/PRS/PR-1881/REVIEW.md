# PR 1881 review - 2026-12-10

**Verdict: do not merge at reviewed head `877af315bec2df6323aafaf2c3f778d075dca040`.**
This is a review only; no workflow or production fix was made.

## Defect and main

The PR addresses a shared cache file, an incorrect Kraken BTC ticker key, and
overbroad symbol replacement. These remain in main's
[`meme_scanner_fixed.php`](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/3e08f1f518c68c92788b648a545457735a038281/findcryptopairs/api/meme_scanner_fixed.php#L68-L75),
[BTC lookup](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/3e08f1f518c68c92788b648a545457735a038281/findcryptopairs/api/meme_scanner_fixed.php#L115-L133)
and [symbol handling](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/3e08f1f518c68c92788b648a545457735a038281/findcryptopairs/api/meme_scanner_fixed.php#L337-L344).

## Does it fix the defect?

The PR separates cache keys and changes symbol handling, but the BTC fix
exposes an incorrect calculation:
[lines 142-151](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/877af315bec2df6323aafaf2c3f778d075dca040/findcryptopairs/api/meme_scanner_fixed.php#L142-L151)
select the newly reachable `XBTUSDT` ticker, then multiply `p[1]` by 100.
[Kraken documents](https://docs.kraken.com/api-reference/market-data/get-ticker-information/)
`p[1]` as the 24-hour volume-weighted average price, not percent change.
At 04:07 UTC its XBTUSDT ticker returned last 48868.9 and 24-hour VWAP
49691.17138; the code would produce 4,969,117.138% and select bull.
The crypto.com BTC fallback still leaves change at zero.

Use an actual rolling 24-hour reference and guard missing or zero values.
Kraken documents `o` as today's open, not necessarily a rolling 24-hour open.
Add fixture-based tests for bull, bear, chop, missing data and both providers.
The symbol unit tests reported in the PR do not cover the regime calculation.

## Risk and run evidence

The changed file is deployed hourly according to the PR, so merging can change
live scoring. Recent scheduled
[run 48468497362](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48468497362)
failed on main; `gh run view --log` concatenated lines 279-286 reported a
successful scan with tier 1 0/7, winners 0 and elapsed 0.411s, while line 366
reported `data_freshness is not fresh`. These are excerpts, not a full log;
zeros alone do not establish why no winners were found. The freshness issue is
also tracked by [issue 1879](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/issues/1879).
Passing PR checks do not exercise the BTC calculation or establish deployment health.

Reported to the PR author:
https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/1881#issuecomment-7574668208

## Duplicate

The listed defects remain on main. No other open PR in the four-item open PR
list at review time had this scanner scope; a full historical duplicate search
was not performed.
