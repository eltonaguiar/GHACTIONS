# gha-summary-report

- run_id: 48160140991 (attempt 1)
- event_type: schedule
- priority_quadrant: Q3
- conclusion: success on 2026-12-08T21:00:05Z (369.0s)
- **verdict: PROVISIONAL_GREEN**
- why: conclusion success, no error line found in the captured excerpt
- evidence: run 48160140991 (success)

## Log evidence

```
     1  ﻿2026-12-08T21:00:14.3674719Z Current runner version: '2.338.2'
     2  2026-12-08T21:00:14.3695571Z ##[group]Runner Image Provisioner
     3  2026-12-08T21:00:14.3696348Z Hosted Compute Agent
     4  2026-12-08T21:00:14.3696784Z Version: 20261111.635
     5  2026-12-08T21:00:14.3697324Z Commit: b8a594ea514ff44cadb5342986c68b1eac6e22ed
     6  2026-12-08T21:00:14.3697917Z Build Date: 2026-11-11T01:49:01Z
     7  2026-12-08T21:00:14.3698453Z Worker ID: {6fe099fd-e0d5-4c1c-a9ee-e05722fa40cb}
     8  2026-12-08T21:00:14.3698999Z Region: us-west-2
     9  2026-12-08T21:00:14.3699737Z Cloud: AWS
    10  2026-12-08T21:00:14.3700159Z ##[endgroup]
    11  2026-12-08T21:00:14.3701217Z ##[group]Operating System
    12  2026-12-08T21:00:14.3701736Z Ubuntu
    13  2026-12-08T21:00:14.3702127Z 26.04.1
    14  2026-12-08T21:00:14.3702571Z LTS
    15  2026-12-08T21:00:14.3702958Z ##[endgroup]
    16  2026-12-08T21:00:14.3703603Z ##[group]Runner Image
    17  2026-12-08T21:00:14.3704128Z Image: ubuntu-26.04
    18  2026-12-08T21:00:14.3704584Z Version: 20261129.15.1
    19  2026-12-08T21:00:14.3705568Z Included Software: https://github.com/actions/runner-images/blob/ubuntu26/20261129.15/images/ubuntu/Ubuntu2604-Readme.md
    20  2026-12-08T21:00:14.3706675Z Image Release: https://github.com/actions/runner-images/releases/tag/ubuntu26%2F20261129.15
    21  2026-12-08T21:00:14.3707451Z ##[endgroup]
    22  2026-12-08T21:00:14.3708379Z ##[group]GITHUB_TOKEN Permissions
    23  2026-12-08T21:00:14.3710458Z Actions: read
    24  2026-12-08T21:00:14.3710910Z Contents: write
    25  2026-12-08T21:00:14.3711344Z Metadata: read
    26  2026-12-08T21:00:14.3711789Z ##[endgroup]
    27  2026-12-08T21:00:14.3713426Z Secret source: Actions
    28  2026-12-08T21:00:14.3714101Z Cache mode: write
    29  2026-12-08T21:00:14.3714638Z Prepare workflow directory
    30  2026-12-08T21:00:14.3958454Z Prepare all required actions
    31  2026-12-08T21:00:14.4013445Z Getting action download info
    32  2026-12-08T21:00:14.7591163Z Download action repository 'actions/checkout@v6' (SHA:d23441a48e516b6c34aea4fa41551a30e30af803)
    33  2026-12-08T21:00:16.7029805Z Download action repository 'actions/setup-python@v6' (SHA:ece7cb06caefa5fff74198d8649806c4678c61a1)
    34  2026-12-08T21:00:16.9712072Z Complete job name: generate-and-publish
    35  2026-12-08T21:00:17.0517854Z ##[group]Run actions/checkout@v6
    36  2026-12-08T21:00:17.0519375Z with:
    37  2026-12-08T21:00:17.0520282Z   fetch-depth: 1
    38  2026-12-08T21:00:17.0521317Z   repository: eltonaguiar/findtorontoevents_antigravity.ca
    39  2026-12-08T21:00:17.0528049Z   token: ***REDACTED***
    40  2026-12-08T21:00:17.0528986Z   ssh-strict: true
```

## Jobs (1)

- 147810225928 `generate-and-publish` → success

## Notes

- Collected from the local tracker + extracted logs: **0 GitHub API calls**.
- Excerpt only; secrets redacted before write. Full archives stay off-repo
  (`CANONICAL.md` rule 3: no raw logs in a public repo).
