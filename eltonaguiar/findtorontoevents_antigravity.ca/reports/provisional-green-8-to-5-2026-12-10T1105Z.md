# 2026-12-10T11:05Z — three PROVISIONAL_GREEN promoted on cited evidence; five stay

`PROVISIONAL_GREEN` means "the last run concluded success and nobody read the log". Eight rows were in that state. Reading
each row's latest completed run:

## Promoted (3)

| workflow | run | the line that decides it |
|---|---|---|
| `crypto-intraday-sim` | `48527954621` | `"resolved": 30,` / `"unresolved": 0,` - the bridge re-resolved 30 ticks intrabar-honestly from real bars, which is the workflow's whole job |
| `deploy-php-snapshot` | `48416044579` | `deployed_snapshot/live-monitor/api/daily_picks.php` (and two sibling paths) - the step names what it deployed |
| `zero-job-run-guard` | `48525970428` | `Artifact zero-job-runs has been successfully uploaded! Final size is 203 bytes. Artifact ID is 16394981400.` - a sweep that finds nothing still produces its artifact, and the upload proves it ran |

## Not promoted (5), with the reason on the record

| workflow | why it stays PROVISIONAL_GREEN |
|---|---|
| `torontoevent-deploy-riseoftheclaw` | run `48529507276` success, but the only domain line is `[FORWARD GATE] 0/1 picks from validated algos (1 unvalidated - still tracked, not blocked)`. That is a gate, not a deploy; no upload confirmation appears |
| `ml-battleground-retrain` | run `48473253379` success, output shows `hub-vintage-guard: OK ... >= origin/main` and `source-reversion-guard: OK` - guards, not a retrain outcome or model artifact |
| `fix-survival` | run `48529741435` success with no line matching saved/wrote/committed/uploaded; nothing to cite |
| `battle_test` | latest completed run is `27452766767` (2026-12-06) - a week old, with no side-effect line |
| `rapid-validation-CLAUDECODE_Feb152026` | run `48505311263` prints `=== Checking Deployed Status ===` and nothing that reports a result |

**Promotion is not a reward for a green run.** In each of the five, the log either proves only that a guard executed or
proves nothing at all, which is exactly what `PROVISIONAL_GREEN` is for. Two of them (`ml-battleground-retrain`,
`torontoevent-deploy-riseoftheclaw`) are one step away - they need their own success line to exist, not a reviewer willing
to infer one.
