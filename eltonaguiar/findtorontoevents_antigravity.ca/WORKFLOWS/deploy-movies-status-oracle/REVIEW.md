# deploy-movies-status-oracle

- run_id: 46849456649 (attempt 1)
- event_type: workflow_dispatch
- priority_quadrant: Q?
- conclusion: success on 2026-12-02T09:17:11Z (37.0s)
- **verdict: PROVISIONAL_GREEN**
- why: conclusion success, no error line found in the captured excerpt
- evidence: run 46849456649 (success)

## Log evidence

```
     1  ﻿2026-12-02T09:17:17.0904504Z Current runner version: '2.338.2'
     2  2026-12-02T09:17:17.0931045Z ##[group]Runner Image Provisioner
     3  2026-12-02T09:17:17.0932105Z Hosted Compute Agent
     4  2026-12-02T09:17:17.0933191Z Version: 20261111.635
     5  2026-12-02T09:17:17.0933923Z Commit: b8a594ea514ff44cadb5342986c68b1eac6e22ed
     6  2026-12-02T09:17:17.0934887Z Build Date: 2026-11-11T01:49:01Z
     7  2026-12-02T09:17:17.0935656Z Worker ID: {aaeef5a7-e3ff-45fe-94c7-036c4f2b094b}
     8  2026-12-02T09:17:17.0936539Z Region: westus2
     9  2026-12-02T09:17:17.0937148Z Cloud: Azure
    10  2026-12-02T09:17:17.0937870Z ##[endgroup]
    11  2026-12-02T09:17:17.0939557Z ##[group]Operating System
    12  2026-12-02T09:17:17.0940333Z Ubuntu
    13  2026-12-02T09:17:17.0940965Z 26.04.1
    14  2026-12-02T09:17:17.0941505Z LTS
    15  2026-12-02T09:17:17.0942322Z ##[endgroup]
    16  2026-12-02T09:17:17.0943161Z ##[group]Runner Image
    17  2026-12-02T09:17:17.0944306Z Image: ubuntu-26.04
    18  2026-12-02T09:17:17.0944939Z Version: 20261122.9.1
    19  2026-12-02T09:17:17.0946369Z Included Software: https://github.com/actions/runner-images/blob/ubuntu26/20261122.9/images/ubuntu/Ubuntu2604-Readme.md
    20  2026-12-02T09:17:17.0948002Z Image Release: https://github.com/actions/runner-images/releases/tag/ubuntu26%2F20261122.9
    21  2026-12-02T09:17:17.0949027Z ##[endgroup]
    22  2026-12-02T09:17:17.0950351Z ##[group]GITHUB_TOKEN Permissions
    23  2026-12-02T09:17:17.0952815Z Contents: read
    24  2026-12-02T09:17:17.0953572Z Metadata: read
    25  2026-12-02T09:17:17.0954244Z ##[endgroup]
    26  2026-12-02T09:17:17.0956544Z Secret source: Actions
    27  2026-12-02T09:17:17.0957682Z Cache mode: write
    28  2026-12-02T09:17:17.0958520Z Prepare workflow directory
    29  2026-12-02T09:17:17.1387606Z Prepare all required actions
    30  2026-12-02T09:17:17.1491393Z Getting action download info
    31  2026-12-02T09:17:17.5515127Z Download action repository 'actions/checkout@v6' (SHA:d23441a48e516b6c34aea4fa41551a30e30af803)
    32  2026-12-02T09:17:17.7554457Z Complete job name: deploy
    33  2026-12-02T09:17:17.8505030Z ##[group]Run actions/checkout@v6
    34  2026-12-02T09:17:17.8506039Z with:
    35  2026-12-02T09:17:17.8506692Z   repository: eltonaguiar/findtorontoevents_antigravity.ca
    36  2026-12-02T09:17:17.8510620Z   token: ***REDACTED***
    37  2026-12-02T09:17:17.8511134Z   ssh-strict: true
    38  2026-12-02T09:17:17.8511660Z   ssh-user: git
    39  2026-12-02T09:17:17.8512200Z   persist-credentials: true
    40  2026-12-02T09:17:17.8512945Z   clean: true
```

## Jobs (1)

- 143350102395 `deploy` → success

## Notes

- Collected from the local tracker + extracted logs: **0 GitHub API calls**.
- Excerpt only; secrets redacted before write. Full archives stay off-repo
  (`CANONICAL.md` rule 3: no raw logs in a public repo).
