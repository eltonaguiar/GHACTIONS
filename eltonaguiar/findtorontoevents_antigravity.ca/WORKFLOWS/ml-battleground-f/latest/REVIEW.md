# ml-battleground-f - badge re-evidencing (batch 15, 2026-12-31)

- **Verdict:** PROVISIONAL_GREEN
- run: 53056119273 (schedule, main, success, 2026-12-31T23:33:53Z)
- workflow: .github/workflows/ml-battleground-f.yml
- reviewed_by: hermes-deepseek-flash

## Evidence (verbatim runtime lines)

```text
2026-12-31T23:34:46.3368115Z 2026-12-31 23:34:46,336 [INFO] Battleground total: 0/21 picks pushed to audit trail
2026-12-31T23:34:46.6631958Z [main baf763db] System F Claws of Doom: sync 2026-12-31 23:34 UTC [skip ci]
2026-12-31T23:34:56.9988897Z Pushed successfully on attempt 1
```

## Mechanism

The repo sync commit baf763db was pushed on attempt 1, but all 21 picks failed to reach the MySQL audit trail (0/21 pushed, record_raw_pick wrote no rows and the SQLite rows were removed), so pick recording silently produced nothing while the job stayed green.

## Next run must show

next run must show a nonzero "Battleground total: N/M picks pushed to audit trail".

## Superseded

Previous latest review was replaced; its history remains under reviews/.
