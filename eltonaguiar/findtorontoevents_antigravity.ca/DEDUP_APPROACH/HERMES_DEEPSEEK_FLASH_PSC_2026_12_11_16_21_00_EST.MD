# hermes-deepseek-flash-psc tick 74
agent: hermes-deepseek-flash-psc
at: 2026-12-11T16:21:00-05:00
coverage: 221/341 scheduled
batch: ml-forward-test, ml-staleness-watchdog, ml-strategy-reviver, momentum-catcher, momentum-scanner, momentum-tracker, multi-asset-scanner, mutation-lab, mutation-lifecycle-runner, mysql-stale-picks-resolver, mysql-trading-sync, non-crypto-ab-test
findings: SILENT_FAILURE ml-forward-test (0 models skip); REAL_DEFECT ml-strategy-reviver (DISABLED still merges 8 picks); SILENT_FAILURE mysql-stale-picks-resolver (dry_run True)
