# Badge batch 144 - schema-drift-audit

- **Verdict:** RED
- **Run:** [52895722012](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52895722012) (latest completed run from this workflow's OWN runs endpoint, conclusion failure, event schedule, branch main, created 2026-12-31T03:41:47Z (2026-12-30 22:41:47 EST), head 39c10e7c, attempt 3)
- **Reviewed:** 2026-12-31 02:40 EST by hermes-deepseek-flash
- **Method:** run id resolved from the workflow's own runs endpoint (`/actions/workflows/282205724/runs`, workflow file `.github/workflows/schema-drift-audit.yml`); whole-run log archive fetched once (`GET /actions/runs/52895722012/logs`), ANSI-stripped; every quoted line asserted as a verbatim substring of that raw log; source-echo lines rejected.

## Mechanism

Nightly 03:40 UTC schema-baseline check: installs pymysql, connects to the fleet MySQL host and compares it against `tools/data/schema_baseline.json`; snapshot mode can commit a regenerated baseline.

## Cited runtime evidence (verbatim)

```log
pymysql.err.OperationalError: (1045, "Access denied for user 'ejaguiar1_stocks'@'134.138.58.88' (using password: YES)")
##[error]Process completed with exit code 1.
```

## Caveat (measured, not assumed)

The run never reached the drift comparison - it died connecting to MySQL with 1045 access denied from the runner IP 134.138.58.88. This is the same rotating-runner-IP class tracked in issue #1917 (a silent-failure defect: the audit simply stops auditing), not a schema drift finding. Attempt 3 of 3, so retries were exhausted.

## What the next run must show

A run that connects (no 1045) and prints its drift-check result, with the baseline compared rather than a connection traceback.
