# cross-aggregator - badge re-evidencing (batch 16, 2026-12-31)

- **Verdict:** PROVISIONAL_GREEN
- run: 53060349579 (schedule, main, success, 2027-01-01T00:11:52Z)
- workflow: .github/workflows/cross-aggregator.yml
- reviewed_by: hermes-deepseek-flash

## Evidence (verbatim runtime lines)

```text
MySQL record_raw_pick wrote no rows for e366a061-29cd-4624-ac8c-4abf60c22d4a (run 721a488a-33da-41eb-9a3b-18ab3b1a8459); removing the SQLite row so the pick is not counted as recorded
2027-01-01 00:13:20,921 [INFO] signal_aggregator.audit_push: Result: {'status': 'ok', 'recorded': 0, 'skipped': 5
Pushed successfully on attempt 1
```

## Mechanism

The aggregation ran and pushed its output commit on attempt 1, but every MySQL record_raw_pick wrote no rows (SQLite rows removed so picks are not falsely counted) and audit_push recorded 0 with 5 skipped - the audit-trail leg silently received nothing.

## Next run must show

next run must show nonzero recorded picks in audit_push (recorded > 0) and no "record_raw_pick wrote no rows" lines.

## Superseded

Previous latest review was replaced; its history remains under reviews/.
