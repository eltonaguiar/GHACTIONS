# gha-job-census

- run_id: 48168564354 (attempt 1)
- event_type: schedule
- priority_quadrant: Q?
- conclusion: success on 2026-12-08T21:44:19Z (52.0s)
- **verdict: PROVISIONAL_GREEN**
- why: conclusion success, no error line found in the captured excerpt
- evidence: run 48168564354 (success)

## Log evidence

```
     1  ﻿2026-12-08T21:44:23.3657238Z Current runner version: '2.338.2'
     2  2026-12-08T21:44:23.3690085Z ##[group]Runner Image Provisioner
     3  2026-12-08T21:44:23.3690989Z Hosted Compute Agent
     4  2026-12-08T21:44:23.3691595Z Version: 20261111.635
     5  2026-12-08T21:44:23.3692345Z Commit: b8a594ea514ff44cadb5342986c68b1eac6e22ed
     6  2026-12-08T21:44:23.3693126Z Build Date: 2026-11-11T01:49:01Z
     7  2026-12-08T21:44:23.3693849Z Worker ID: {a769ec0a-60e4-45dd-9265-98cfd9458187}
     8  2026-12-08T21:44:23.3694582Z Region: eastus
     9  2026-12-08T21:44:23.3695170Z Cloud: Azure
    10  2026-12-08T21:44:23.3695739Z ##[endgroup]
    11  2026-12-08T21:44:23.3697276Z ##[group]Operating System
    12  2026-12-08T21:44:23.3698033Z Ubuntu
    13  2026-12-08T21:44:23.3699011Z 26.04.1
    14  2026-12-08T21:44:23.3699612Z LTS
    15  2026-12-08T21:44:23.3700202Z ##[endgroup]
    16  2026-12-08T21:44:23.3700807Z ##[group]Runner Image
    17  2026-12-08T21:44:23.3701426Z Image: ubuntu-26.04
    18  2026-12-08T21:44:23.3702102Z Version: 20261129.15.1
    19  2026-12-08T21:44:23.3703366Z Included Software: https://github.com/actions/runner-images/blob/ubuntu26/20261129.15/images/ubuntu/Ubuntu2604-Readme.md
    20  2026-12-08T21:44:23.3704967Z Image Release: https://github.com/actions/runner-images/releases/tag/ubuntu26%2F20261129.15
    21  2026-12-08T21:44:23.3706356Z ##[endgroup]
    22  2026-12-08T21:44:23.3707631Z ##[group]GITHUB_TOKEN Permissions
    23  2026-12-08T21:44:23.3710237Z Actions: read
    24  2026-12-08T21:44:23.3710927Z Contents: write
    25  2026-12-08T21:44:23.3711496Z Metadata: read
    26  2026-12-08T21:44:23.3712097Z ##[endgroup]
    27  2026-12-08T21:44:23.3714309Z Secret source: Actions
    28  2026-12-08T21:44:23.3715322Z Cache mode: write
    29  2026-12-08T21:44:23.3716293Z Prepare workflow directory
    30  2026-12-08T21:44:23.4551582Z Prepare all required actions
    31  2026-12-08T21:44:23.4664232Z Getting action download info
    32  2026-12-08T21:44:23.6272858Z Download action repository 'actions/checkout@v7' (SHA:3d3c42e5aac5ba805825da76410c181273ba90b1)
    33  2026-12-08T21:44:23.7215343Z Download action repository 'actions/setup-python@v6' (SHA:ece7cb06caefa5fff74198d8649806c4678c61a1)
    34  2026-12-08T21:44:23.8760622Z Complete job name: census
    35  2026-12-08T21:44:23.9627833Z ##[group]Run actions/checkout@v7
    36  2026-12-08T21:44:23.9628945Z with:
    37  2026-12-08T21:44:23.9629515Z   repository: eltonaguiar/findtorontoevents_antigravity.ca
    38  2026-12-08T21:44:23.9633406Z   token: ***REDACTED***
    39  2026-12-08T21:44:23.9633847Z   ssh-strict: true
    40  2026-12-08T21:44:23.9634292Z   ssh-user: git
```

## Jobs (1)

- 147840016436 `census` → success

## Notes

- Collected from the local tracker + extracted logs: **0 GitHub API calls**.
- Excerpt only; secrets redacted before write. Full archives stay off-repo
  (`CANONICAL.md` rule 3: no raw logs in a public repo).
