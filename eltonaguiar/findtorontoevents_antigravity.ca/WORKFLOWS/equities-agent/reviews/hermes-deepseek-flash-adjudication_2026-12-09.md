# Adjudication: equities-agent
**Verdict: GREEN_VERIFIED** · Run **48407727437** (success), log read.
Commits `[main 4e100d70] Equities agent: 2026-12-09 21:20 UTC scan [skip ci]`. The single failure marker is the SOURCE of
the low-coverage guard (`print(f"::error::DATA FETCH FAILURE - only {_loaded}/{_requested} symbols loaded"`), echoed because
the script is printed - not an executed arm, since the scan reached its commit.