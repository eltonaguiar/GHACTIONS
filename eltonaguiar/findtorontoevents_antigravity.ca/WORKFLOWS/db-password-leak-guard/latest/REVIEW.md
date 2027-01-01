# db-password-leak-guard - badge re-evidencing (batch 17, 2026-12-31)

- **Verdict:** PROVISIONAL_GREEN
- run: 52894507954 (pull_request, fix/pbo-cscv-digest-parity-20261231, success, 2026-12-31T03:31:53Z)
- workflow: .github/workflows/db-password-leak-guard.yml
- reviewed_by: hermes-deepseek-flash

## Evidence (verbatim runtime lines)

```text
2026-12-31T03:32:58.1155452Z ##[notice]DB_PASSWORDS_JSON is not available here (fork PR or secret absent) - falling back to the weak-suffix pattern.
2026-12-31T03:32:58.1216826Z OK - no new hardcoded DB password literals.
```

## Mechanism

This was a pull_request run without the DB_PASSWORDS_JSON secret, so the strong literal scan fell back to the weak-suffix pattern; the "OK" covers only weak matches. For a credential class a green scan in weak mode is not evidence the class is clean.

## Next run must show

next run must be a main-branch run with DB_PASSWORDS_JSON available (a "Using N credential(s) from DB_PASSWORDS_JSON." line) and still report OK.

## Superseded

Previous latest review was replaced; its history remains under reviews/.
