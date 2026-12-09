# Adjudication: claudes-test-portfolios
**Verdict: MASKED** · Run **48424498250** (concluded success), log read.
    [main 7fdb5e7b] chore(claudes-test): update portfolio state [skip ci]
    DB sync skipped: Missing required environment variables: AUDIT_DB_HOST, AUDIT_DB_USER, AUDIT_DB_PASS, AUDIT_DB_NAME
    print("::error::FTP credentials not set - this workflow only runs on main, where they must exist")
The portfolio state commit lands, so the job looks healthy - but BOTH downstream sinks are skipped: the DB sync has no
credentials in this job and the FTP path reports its credentials missing. The portfolio is test data that never reaches
the audit DB.
## Fix
Wire AUDIT_DB_* and the FTP secrets into this workflow, or drop the sync steps so the green means what it says.