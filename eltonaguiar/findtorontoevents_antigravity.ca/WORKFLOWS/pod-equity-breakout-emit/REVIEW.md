# pod-equity-breakout-emit

- run_id: 45923973282 (attempt 1)
- event_type: workflow_dispatch
- priority_quadrant: Q?
- conclusion: success on 2026-11-27T01:41:11Z (47.0s)
- **verdict: PROVISIONAL_GREEN**
- why: conclusion success, no error line found in the captured excerpt
- evidence: run 45923973282 (success)

## Log evidence

```
     1  ﻿2026-11-27T01:41:16.1010157Z Current runner version: '2.338.2'
     2  2026-11-27T01:41:16.1035481Z ##[group]Runner Image Provisioner
     3  2026-11-27T01:41:16.1036449Z Hosted Compute Agent
     4  2026-11-27T01:41:16.1037072Z Version: 20261111.635
     5  2026-11-27T01:41:16.1037900Z Commit: b8a594ea514ff44cadb5342986c68b1eac6e22ed
     6  2026-11-27T01:41:16.1038678Z Build Date: 2026-11-11T01:49:01Z
     7  2026-11-27T01:41:16.1039448Z Worker ID: {0998c319-cd6b-4063-97b8-27ee599ea43e}
     8  2026-11-27T01:41:16.1040181Z Region: westus
     9  2026-11-27T01:41:16.1040851Z Cloud: Azure
    10  2026-11-27T01:41:16.1041677Z ##[endgroup]
    11  2026-11-27T01:41:16.1043219Z ##[group]Operating System
    12  2026-11-27T01:41:16.1043979Z Ubuntu
    13  2026-11-27T01:41:16.1044559Z 26.04.1
    14  2026-11-27T01:41:16.1045167Z LTS
    15  2026-11-27T01:41:16.1045719Z ##[endgroup]
    16  2026-11-27T01:41:16.1046302Z ##[group]Runner Image
    17  2026-11-27T01:41:16.1047011Z Image: ubuntu-26.04
    18  2026-11-27T01:41:16.1047610Z Version: 20261122.9.1
    19  2026-11-27T01:41:16.1048977Z Included Software: https://github.com/actions/runner-images/blob/ubuntu26/20261122.9/images/ubuntu/Ubuntu2604-Readme.md
    20  2026-11-27T01:41:16.1050538Z Image Release: https://github.com/actions/runner-images/releases/tag/ubuntu26%2F20261122.9
    21  2026-11-27T01:41:16.1052076Z ##[endgroup]
    22  2026-11-27T01:41:16.1053238Z ##[group]GITHUB_TOKEN Permissions
    23  2026-11-27T01:41:16.1055244Z Contents: read
    24  2026-11-27T01:41:16.1055868Z Metadata: read
    25  2026-11-27T01:41:16.1057069Z ##[endgroup]
    26  2026-11-27T01:41:16.1059403Z Secret source: Actions
    27  2026-11-27T01:41:16.1060464Z Cache mode: write
    28  2026-11-27T01:41:16.1061181Z Prepare workflow directory
    29  2026-11-27T01:41:16.1407449Z Prepare all required actions
    30  2026-11-27T01:41:16.1479863Z Getting action download info
    31  2026-11-27T01:41:16.4714036Z Download action repository 'actions/checkout@v4' (SHA:11d5960a326750d5838078e36cf38b85af677262)
    32  2026-11-27T01:41:16.5935586Z Download action repository 'actions/setup-python@v5' (SHA:a26af69be951a213d495a4c3e4e4022e16d87065)
    33  2026-11-27T01:41:16.7552840Z Complete job name: emit
    34  2026-11-27T01:41:16.8420375Z ##[group]Run actions/checkout@v4
    35  2026-11-27T01:41:16.8421289Z with:
    36  2026-11-27T01:41:16.8422050Z   repository: eltonaguiar/findtorontoevents_antigravity.ca
    37  2026-11-27T01:41:16.8426246Z   token: ***REDACTED***
    38  2026-11-27T01:41:16.8426710Z   ssh-strict: true
    39  2026-11-27T01:41:16.8427169Z   ssh-user: git
    40  2026-11-27T01:41:16.8427630Z   persist-credentials: true
```

## Jobs (1)

- 140260940402 `emit` → success

## Notes

- Collected from the local tracker + extracted logs: **0 GitHub API calls**.
- Excerpt only; secrets redacted before write. Full archives stay off-repo
  (`CANONICAL.md` rule 3: no raw logs in a public repo).
