# fetch-movies

- run_id: 45777474930 (attempt 1)
- event_type: workflow_dispatch
- priority_quadrant: Q?
- conclusion: success on 2026-11-26T07:43:43Z (39.0s)
- **verdict: PROVISIONAL_GREEN**
- why: conclusion success, no error line found in the captured excerpt
- evidence: run 45777474930 (success)

## Log evidence

```
     1  ﻿2026-11-26T07:43:46.8733777Z Current runner version: '2.338.2'
     2  2026-11-26T07:43:46.8770827Z ##[group]Runner Image Provisioner
     3  2026-11-26T07:43:46.8772473Z Hosted Compute Agent
     4  2026-11-26T07:43:46.8773554Z Version: 20261111.635
     5  2026-11-26T07:43:46.8774754Z Commit: b8a594ea514ff44cadb5342986c68b1eac6e22ed
     6  2026-11-26T07:43:46.8776095Z Build Date: 2026-11-11T01:49:01Z
     7  2026-11-26T07:43:46.8777316Z Worker ID: {1d60b89b-2d97-41d8-acce-632ff9f08b89}
     8  2026-11-26T07:43:46.8778763Z Region: eastus
     9  2026-11-26T07:43:46.8779750Z Cloud: Azure
    10  2026-11-26T07:43:46.8781100Z ##[endgroup]
    11  2026-11-26T07:43:46.8783662Z ##[group]Operating System
    12  2026-11-26T07:43:46.8784947Z Ubuntu
    13  2026-11-26T07:43:46.8785876Z 26.04.1
    14  2026-11-26T07:43:46.8786746Z LTS
    15  2026-11-26T07:43:46.8787765Z ##[endgroup]
    16  2026-11-26T07:43:46.8788842Z ##[group]Runner Image
    17  2026-11-26T07:43:46.8790108Z Image: ubuntu-26.04
    18  2026-11-26T07:43:46.8791372Z Version: 20261116.202.1
    19  2026-11-26T07:43:46.8793770Z Included Software: https://github.com/actions/runner-images/blob/ubuntu26/20261116.202/images/ubuntu/Ubuntu2604-Readme.md
    20  2026-11-26T07:43:46.8796699Z Image Release: https://github.com/actions/runner-images/releases/tag/ubuntu26%2F20261116.202
    21  2026-11-26T07:43:46.8798558Z ##[endgroup]
    22  2026-11-26T07:43:46.8801238Z ##[group]GITHUB_TOKEN Permissions
    23  2026-11-26T07:43:46.8804210Z Contents: read
    24  2026-11-26T07:43:46.8805470Z Metadata: read
    25  2026-11-26T07:43:46.8806585Z ##[endgroup]
    26  2026-11-26T07:43:46.8809989Z Secret source: Actions
    27  2026-11-26T07:43:46.8811780Z Cache mode: write
    28  2026-11-26T07:43:46.8813396Z Prepare workflow directory
    29  2026-11-26T07:43:46.9314328Z Prepare all required actions
    30  2026-11-26T07:43:46.9425435Z Getting action download info
    31  2026-11-26T07:43:47.1098026Z Download action repository 'actions/checkout@v6' (SHA:d23441a48e516b6c34aea4fa41551a30e30af803)
    32  2026-11-26T07:43:47.2846872Z Download action repository 'actions/setup-python@v6' (SHA:ece7cb06caefa5fff74198d8649806c4678c61a1)
    33  2026-11-26T07:43:47.4807196Z Complete job name: refresh
    34  2026-11-26T07:43:47.5936054Z ##[group]Run actions/checkout@v6
    35  2026-11-26T07:43:47.5937030Z with:
    36  2026-11-26T07:43:47.5937633Z   repository: eltonaguiar/findtorontoevents_antigravity.ca
    37  2026-11-26T07:43:47.5942002Z   token: ***REDACTED***
    38  2026-11-26T07:43:47.5942506Z   ssh-strict: true
    39  2026-11-26T07:43:47.5942982Z   ssh-user: git
    40  2026-11-26T07:43:47.5943476Z   persist-credentials: true
```

## Jobs (1)

- 139764548081 `refresh` → success

## Notes

- Collected from the local tracker + extracted logs: **0 GitHub API calls**.
- Excerpt only; secrets redacted before write. Full archives stay off-repo
  (`CANONICAL.md` rule 3: no raw logs in a public repo).
