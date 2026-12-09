# clear-channel-command

- run_id: 48174926668 (attempt 1)
- event_type: workflow_dispatch
- priority_quadrant: Q3
- conclusion: success on 2026-12-08T22:18:26Z (43.0s)
- **verdict: RED**
- why: stays RED: run 48174926668 is success, which is a candidate validation run, not a fix proof
- evidence: run 48174926668 (success)

## Log evidence

```
     1  ﻿2026-12-08T22:18:30.8185299Z Current runner version: '2.338.2'
     2  2026-12-08T22:18:30.8222809Z ##[group]Runner Image Provisioner
     3  2026-12-08T22:18:30.8224339Z Hosted Compute Agent
     4  2026-12-08T22:18:30.8225681Z Version: 20261111.635
     5  2026-12-08T22:18:30.8226951Z Commit: b8a594ea514ff44cadb5342986c68b1eac6e22ed
     6  2026-12-08T22:18:30.8229014Z Build Date: 2026-11-11T01:49:01Z
     7  2026-12-08T22:18:30.8230641Z Worker ID: {d91e432d-55ed-42be-bd1d-df1994706ede}
     8  2026-12-08T22:18:30.8232130Z Region: centralus
     9  2026-12-08T22:18:30.8233412Z Cloud: Azure
    10  2026-12-08T22:18:30.8234608Z ##[endgroup]
    11  2026-12-08T22:18:30.8236737Z ##[group]Operating System
    12  2026-12-08T22:18:30.8237494Z Ubuntu
    13  2026-12-08T22:18:30.8238177Z 26.04.1
    14  2026-12-08T22:18:30.8238776Z LTS
    15  2026-12-08T22:18:30.8239443Z ##[endgroup]
    16  2026-12-08T22:18:30.8240441Z ##[group]Runner Image
    17  2026-12-08T22:18:30.8241103Z Image: ubuntu-26.04
    18  2026-12-08T22:18:30.8241794Z Version: 20261129.15.1
    19  2026-12-08T22:18:30.8243201Z Included Software: https://github.com/actions/runner-images/blob/ubuntu26/20261129.15/images/ubuntu/Ubuntu2604-Readme.md
    20  2026-12-08T22:18:30.8244808Z Image Release: https://github.com/actions/runner-images/releases/tag/ubuntu26%2F20261129.15
    21  2026-12-08T22:18:30.8245884Z ##[endgroup]
    22  2026-12-08T22:18:30.8247195Z ##[group]GITHUB_TOKEN Permissions
    23  2026-12-08T22:18:30.8249777Z Contents: read
    24  2026-12-08T22:18:30.8250445Z Metadata: read
    25  2026-12-08T22:18:30.8251167Z Packages: read
    26  2026-12-08T22:18:30.8251840Z ##[endgroup]
    27  2026-12-08T22:18:30.8254030Z Secret source: Actions
    28  2026-12-08T22:18:30.8255081Z Cache mode: write
    29  2026-12-08T22:18:30.8256242Z Prepare workflow directory
    30  2026-12-08T22:18:30.8695673Z Prepare all required actions
    31  2026-12-08T22:18:30.8782390Z Getting action download info
    32  2026-12-08T22:18:31.1232455Z Download action repository 'actions/checkout@v6' (SHA:d23441a48e516b6c34aea4fa41551a30e30af803)
    33  2026-12-08T22:18:31.2345521Z Download action repository 'actions/setup-python@v6' (SHA:ece7cb06caefa5fff74198d8649806c4678c61a1)
    34  2026-12-08T22:18:31.4291121Z Complete job name: clear-channel
    35  2026-12-08T22:18:31.5186075Z ##[group]Run actions/checkout@v6
    36  2026-12-08T22:18:31.5187003Z with:
    37  2026-12-08T22:18:31.5187623Z   repository: eltonaguiar/findtorontoevents_antigravity.ca
    38  2026-12-08T22:18:31.5192044Z   token: ***REDACTED***
    39  2026-12-08T22:18:31.5192512Z   ssh-strict: true
    40  2026-12-08T22:18:31.5192990Z   ssh-user: git
```

## Jobs (1)

- 147862305983 `clear-channel` → success

## Notes

- Collected from the local tracker + extracted logs: **0 GitHub API calls**.
- Excerpt only; secrets redacted before write. Full archives stay off-repo
  (`CANONICAL.md` rule 3: no raw logs in a public repo).
