# Silent-failure remediation plan - 2026-12-09

Groups the 140 SILENT_FAILURE workflows from `reports/evidence-reviews-2026-12-09.csv` (success conclusion, failure
markers in the log) into seven fix classes, each with one mechanical fix and one verification.

## Classes

| class | workflows | markers | status against main (2026-12-09) |
|---|---|---|---|
| sys.path / repo-root import | 22 | 1471 | LANDED in #1728 (+20 files already fixed); 22 workflows covered |
| missing pip dependency | 13 | 3056 | PARTIALLY LANDED: fredapi + pandas-datareader are on main; the rest unverified |
| reader before writer (missing_file) | 17 | 516 | open |
| dead upstream endpoint (http_404_410) | 21 | 1473 | open |
| auth / 403 (http_401_403) | 22 | 1375 | open |
| rate limit / timeout | 43 | 2014 | open (largest class, mostly benign retries) |
| unhandled exception / traceback | 2 | 73 | open (2 workflows) |

## Verification rule for every class

Absence of the marker in the **next run's log** — never a green conclusion. Every one of these 140 workflows
already concludes `success`; that is the definition of the class.

## Highest leverage

- `dynamic-alpha-engine`
- `alpha-engine-live`
- `alpha-engine-fast`
- `audit-dashboard`
- `copy-trader-intelligence`
- `pead-shadow-collector`
- `analyst-tracker`
- `social-prediction-tracker`
- `picks-now-refresh`
- `ml-monthly-retrain`

## Caveats

- Class membership came from log-marker patterns, not from reading each script. A "missing pip dependency" row can
  also be a transitive import; confirm the package name before editing requirements.
- The counts are marker occurrences, not failures — one missing module on a hot path repeats hundreds of times
  in a single run.
- The `rate limit / timeout` class (43 workflows, 2,014 markers) is likely the least actionable: most such
  markers accompany a successful retry. Treat it as capacity information, not a defect list.

