# deploy-php-snapshot - badge re-evidencing (batch 17, 2026-12-31)

- **Verdict:** PROVISIONAL_GREEN
- run: 48416044579 (workflow_dispatch, main, success, 2026-12-09T22:03:40Z)
- workflow: .github/workflows/deploy-php-snapshot.yml
- reviewed_by: hermes-deepseek-flash

## Evidence (verbatim runtime lines)

```text
2026-12-09T22:04:20.0151531Z No syntax errors detected in deployed_snapshot/findstocks2_global/api/picks2.php
```

## Mechanism

This workflow_dispatch ran with the default dry_run=true, so the Upload and Verify steps were skipped by their `if: inputs.dry_run == false` guards; only the credential-refusal + php -l gate executed (11/11 files linted). The upload path is unproven by this run.

## Next run must show

next run must be a dispatch with dry_run=false showing "uploading deployed_snapshot/... -> /findtorontoevents.ca/..." lines and the verify step's endpoint answers.

## Superseded

Previous latest review was replaced; its history remains under reviews/.
