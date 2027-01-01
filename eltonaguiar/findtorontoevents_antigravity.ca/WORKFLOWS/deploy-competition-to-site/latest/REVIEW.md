# deploy-competition-to-site - badge re-evidencing (batch 17, 2026-12-31)

- **Verdict:** GREEN_VERIFIED
- run: 53065988225 (workflow_run, main, success, 2027-01-01T01:00:05Z)
- workflow: .github/workflows/deploy-competition-to-site.yml
- reviewed_by: hermes-deepseek-flash

## Evidence (verbatim runtime lines)

```text
2027-01-01T01:01:15.1270580Z Upload complete
2027-01-01T01:01:15.1494897Z === Deployed to findtorontoevents.ca ===
2027-01-01T01:01:17.2612702Z === Mirrored audit files to tdotevent.ca ===
```

## Mechanism

Real FTP side effects with credentials present: lftp uploaded to findtorontoevents.ca and then mirrored the audit files to tdotevent.ca. The diff gate line ("claudes_test_dashboard.json differs from the live copy") is the gate working, not a failure.

## Next run must show

next run must show the same Upload complete / Deployed / Mirrored lines; a run where the diff gate skips everything should say so explicitly.

## Superseded

Previous latest review was replaced; its history remains under reviews/.
