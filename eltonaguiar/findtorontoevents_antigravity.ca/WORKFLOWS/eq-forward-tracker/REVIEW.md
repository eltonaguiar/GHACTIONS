# eq-forward-tracker

- run_id: 48190412302 (attempt 1)
- event_type: schedule
- priority_quadrant: Q3
- conclusion: success on 2026-12-08T23:49:56Z (47.0s)
- **verdict: RED**
- why: stays RED: run 48190412302 is success, which is a candidate validation run, not a fix proof
- evidence: run 48190412302 (success)

## Log evidence

```
     1  ﻿2026-12-08T23:50:01.1607522Z Current runner version: '2.338.2'
     2  2026-12-08T23:50:01.1625465Z ##[group]Runner Image Provisioner
     3  2026-12-08T23:50:01.1626142Z Hosted Compute Agent
     4  2026-12-08T23:50:01.1626607Z Version: 20261111.635
     5  2026-12-08T23:50:01.1627082Z Commit: b8a594ea514ff44cadb5342986c68b1eac6e22ed
     6  2026-12-08T23:50:01.1627601Z Build Date: 2026-11-11T01:49:01Z
     7  2026-12-08T23:50:01.1628396Z Worker ID: {b20cc1d8-437d-44e1-b098-b1d5ecf4b54a}
     8  2026-12-08T23:50:01.1628960Z Region: us-west-2
     9  2026-12-08T23:50:01.1629402Z Cloud: AWS
    10  2026-12-08T23:50:01.1629796Z ##[endgroup]
    11  2026-12-08T23:50:01.1630741Z ##[group]Operating System
    12  2026-12-08T23:50:01.1631209Z Ubuntu
    13  2026-12-08T23:50:01.1631580Z 26.04.1
    14  2026-12-08T23:50:01.1631952Z LTS
    15  2026-12-08T23:50:01.1632351Z ##[endgroup]
    16  2026-12-08T23:50:01.1632768Z ##[group]Runner Image
    17  2026-12-08T23:50:01.1633217Z Image: ubuntu-26.04
    18  2026-12-08T23:50:01.1633623Z Version: 20261129.15.1
    19  2026-12-08T23:50:01.1634759Z Included Software: https://github.com/actions/runner-images/blob/ubuntu26/20261129.15/images/ubuntu/Ubuntu2604-Readme.md
    20  2026-12-08T23:50:01.1635859Z Image Release: https://github.com/actions/runner-images/releases/tag/ubuntu26%2F20261129.15
    21  2026-12-08T23:50:01.1636566Z ##[endgroup]
    22  2026-12-08T23:50:01.1637357Z ##[group]GITHUB_TOKEN Permissions
    23  2026-12-08T23:50:01.1639314Z Contents: write
    24  2026-12-08T23:50:01.1639764Z Metadata: read
    25  2026-12-08T23:50:01.1640176Z ##[endgroup]
    26  2026-12-08T23:50:01.1641610Z Secret source: Actions
    27  2026-12-08T23:50:01.1642310Z Cache mode: write
    28  2026-12-08T23:50:01.1642788Z Prepare workflow directory
    29  2026-12-08T23:50:01.1865962Z Prepare all required actions
    30  2026-12-08T23:50:01.1915722Z Getting action download info
    31  2026-12-08T23:50:01.4996516Z Download action repository 'actions/checkout@v7' (SHA:3d3c42e5aac5ba805825da76410c181273ba90b1)
    32  2026-12-08T23:50:03.5481126Z Download action repository 'actions/setup-python@v7' (SHA:6d4fd22b20465ccc0f7354476588e8df7c9ca0e0)
    33  2026-12-08T23:50:03.7811490Z Complete job name: track
    34  2026-12-08T23:50:03.8563256Z ##[group]Run actions/checkout@v7
    35  2026-12-08T23:50:03.8564426Z with:
    36  2026-12-08T23:50:03.8565626Z   token: ***REDACTED***
    37  2026-12-08T23:50:03.8566597Z   repository: eltonaguiar/findtorontoevents_antigravity.ca
    38  2026-12-08T23:50:03.8568079Z   ssh-strict: true
    39  2026-12-08T23:50:03.8568953Z   ssh-user: git
    40  2026-12-08T23:50:03.8569829Z   persist-credentials: true
```

## Jobs (1)

- 147916450301 `track` → success

## Notes

- Collected from the local tracker + extracted logs: **0 GitHub API calls**.
- Excerpt only; secrets redacted before write. Full archives stay off-repo
  (`CANONICAL.md` rule 3: no raw logs in a public repo).
