# taste-profile-scan - badge re-evidencing (batch 13, 2026-12-31)

- **Verdict:** GREEN_VERIFIED
- run: 52052255581 (schedule, main, success, 2026-12-27T03:44Z)
- workflow: .github/workflows/taste-profile-scan.yml
- reviewed_by: hermes-deepseek-flash

## Evidence (verbatim runtime lines)

```text
2026-12-27T03:44:38.0924486Z Saved taste profile to taste_profile.json
2026-12-27T03:44:39.2147770Z Artifact taste-profile-data has been successfully uploaded! Final size is 170325 bytes. Artifact ID is 17953166374
2026-12-27T03:44:47.2922941Z [main 2b4ce6e3f5] Update taste profile scan [skip ci]
```

## Mechanism

YouTube taste-profile scan saved taste_profile.json, uploaded the 170,325-byte artifact 17953166374 and committed 2b4ce6e3f5 with the profile files for the partial deploy.

## Next run must show

next run rebuilds the profile, uploads the artifact, and commits the updated JSON.

## Superseded

Previous latest review was replaced; its history remains under reviews/.
