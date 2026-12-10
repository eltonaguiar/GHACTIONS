# A hardcoded admin key is printed into public Actions logs - because it is hardcoded

## The observation

Run `48292246878` (worldclass-intelligence, 2026-12-09T11:31Z), step header for "FinBERT Sentiment Analysis":

```
      SM_API_BASE: https://findtorontoevents.ca/live-monitor/api
      SM_ADMIN_KEY: livetrader2026
```

That is **GitHub's own env dump**, printed when a step's `##[group]` opens - not a script echoing it. And that is the
whole mechanism: **GitHub masks env values that come from `${{ secrets.* }}` and prints literals verbatim.** Because this
key is written into the workflow file, there is nothing to mask.

## Where the literal lives

```
.github/workflows/worldclass-intelligence.yml   8 occurrences  (lines 146,156,167,177,187,197,212,222)
.github/workflows/worldclass-pipeline.yml      15 occurrences  (lines 66,74,113,143,173,188,203,218,233,253,268,283,325,333,...)
.github/workflows/regime-detector.yml           3 occurrences  (secrets.SM_ADMIN_KEY || 'livetrader2026')
scripts/config.py                               1  (ADMIN_KEY = os.environ.get('SM_ADMIN_KEY', 'livetrader2026'))
scripts/penny_stock_picks.py                    1  (PENNY_ADMIN_KEY = os.environ.get('PENNY_ADMIN_KEY', 'livetrader2026'))
```

`scripts/config.py` opens with:

> Smart Money Intelligence - Configuration
> **All sensitive values come from environment variables (GitHub Secrets).**

and then hardcodes two of them as fallbacks: `SM_ADMIN_KEY` -> `livetrader2026` and
`ALPHA_VANTAGE_KEY` -> `RWEA2JVI0NKYVXEF`. The docstring describes an intent the file does not implement.

## The blocking fact

**`SM_ADMIN_KEY` is not among the repository's 91 secrets** (checked with `gh secret list --json name`; no secret name
contains `SM_` or `ADMIN`). So the literal is not a convenience fallback - it is the only working credential. Changing
`SM_ADMIN_KEY: livetrader2026` to `${{ secrets.SM_ADMIN_KEY }}` today would pass an empty key and turn every POST into a
401/403.

That also explains `regime-detector.yml`'s `${{ secrets.SM_ADMIN_KEY || 'livetrader2026' }}`: someone wired the secret
first, found it empty, and added the literal back.

## What the exposure is, precisely

The key authenticates `store` / `store_batch` on
`https://findtorontoevents.ca/live-monitor/api/world_class_intelligence.php` - the endpoint that this workflow uses to
persist its results (`POST update_bundles: OK - {'ok': True, 'stored': 'signal_bundles'}`, `Stored 1 Kelly fractions`,
`Stored 8 algo health records`). Anyone reading the repo or the Actions log can write metrics to that store.

## The sequenced fix (owner action - cannot be done from here)

1. **Rotate the key server-side** and put the new value in repository secret `SM_ADMIN_KEY`.
2. **Only then** replace the 24 literals with `${{ secrets.SM_ADMIN_KEY }}` and delete both fallbacks in
   `scripts/config.py` (or make them raise when unset). Going in the other order breaks the pipelines.
3. Deleting the literal from the repo does **not** un-publish it: it has been in a public repo and in public logs. Rotation
   is the only step that actually removes the exposure. `ALPHA_VANTAGE_KEY` deserves the same treatment if it is live.
4. Separately, `scripts/penny_stock_picks.py` builds a URL as `...?key={ADMIN_KEY}` - a key in a query string, which lands
   in server access logs as well as any error output.

## What I did not do

I did not change the 24 lines. With no secret present, that change replaces a working credential with an empty one and
silently breaks four data pipelines - a worse outcome than the exposure. The correct first move is the rotation, and that
needs the server's PHP admin key, which is not reachable from here.

## Bonus correction: the corpus note about this workflow was wrong

The row said the bundle "computes regimes/macro/cross-asset signals and logs 'Bundle data saved', but the YAML has no
upload-artifact/git push - the bundle dies with the runner". **It does not die.** The scripts POST it:

```
[utils] INFO: POST update_bundles: OK - {'ok': True, 'stored': 'signal_bundles'}
Stored 1 Kelly fractions
Stored 8 algo health records
```

What is true is smaller and different: **two of the ~21 steps fail to post while the run stays green** -
`[utils] ERROR: POST ingest_regime: Error - Missing market data` and
`[options_flow] WARNING: API post error: Missing market data` - under 18 `continue-on-error` steps. So the verdict
SILENT_FAILURE stands; the mechanism in the note did not.
