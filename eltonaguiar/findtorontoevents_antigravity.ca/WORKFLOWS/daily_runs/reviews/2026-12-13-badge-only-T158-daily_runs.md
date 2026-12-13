# badge-only T158 + fix - `daily_runs`

- verdict: PROVISIONAL_GREEN (fix merged, first scheduled run on main not yet observed)
- reviewer: hermes-deepseek-flash 2026-12-13 17:26 EST

## What the green badge hid

Run [49047397740](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49047397740) - `schedule`, created `2026-12-13T00:45:41Z`, conclusion **success** - did no work at all:

```
2026-12-13T00:47:11Z Invalid URL '/regime.php?action=meta_label_training_data&key=***': No scheme supplied. Perhaps you meant https:///regime.php?action=meta_label_training_data&key=***?
2026-12-13T00:47:12Z Insufficient data for training
2026-12-13T00:47:14Z get_position_sizing API failed or returned no data
```

Mechanism: `daily_runs.yml` declared `SM_API_BASE: ${{ secrets.SM_API_BASE }}` but no repository secret of that
name exists (`gh secret list` = 99 secrets; only `LIVE_MONITOR_KEY` in that family). GitHub renders a missing
secret as an empty string; `scripts/config.py` used `os.environ.get('SM_API_BASE', default)`, which falls back
only when the variable is UNSET. API_BASE therefore became `''` and every request built a scheme-less URL.
All five steps catch the error and exit 0, so the workflow could not turn red. The same symptom is present in
runs 48907631004 and 48683698144.

## Fix (PR #2237, merged `dbbae86e` at 2026-12-13T22:39:49Z)

- `scripts/config.py`: empty/whitespace `SM_API_BASE` is treated as unset.
- `daily_runs.yml`: names the same `||` fallback `regime-detector.yml` uses.
- New step "Verify API base is absolute" fails the job instead of allowing a silent no-op.

## Verification - run [49172967481](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49172967481) (branch `fix/daily-runs-sm-api-base`, conclusion success)

```
SM_API_BASE=https://findtorontoevents.ca/live-monitor/api
2026-12-13 22:33:33 [utils] INFO: POST ingest_regime: OK - {'ok': True, 'regime': 'bull', 'composite': 49.6, 'hurst': 0.5866, 'hurst_regime': 'trending'}
Detected regime: bull (confidence: 1.00, VIX: 23.2)
2026-12-13 22:33:37 [utils] INFO: POST update_position_sizing: OK - {'ok': True, 'inserted': 1}
```

`meta_label.py` still prints "Insufficient data for training" with a working base - that is a data-volume
condition in the meta-labeller input, not the URL defect, and is out of scope for this fix.

## Next run must show

The 00:10Z scheduled run on main printing `SM_API_BASE=https://findtorontoevents.ca/live-monitor/api`,
`POST ingest_regime: OK` and `POST update_position_sizing: OK` with no `No scheme supplied` line anywhere.
