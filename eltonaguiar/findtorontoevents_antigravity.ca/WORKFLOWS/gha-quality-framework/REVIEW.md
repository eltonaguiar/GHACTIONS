# gha-quality-framework

- run_id: 48160131098 (attempt 1)
- event_type: schedule
- priority_quadrant: Q3
- conclusion: success on 2026-12-08T21:00:02Z (41.0s)
- **verdict: PROVISIONAL_GREEN**
- why: conclusion success, no error line found in the captured excerpt
- evidence: run 48160131098 (success)

## Log evidence

```
     1  ﻿2026-12-08T21:00:06.9916407Z Current runner version: '2.338.2'
     2  2026-12-08T21:00:06.9937716Z ##[group]Runner Image Provisioner
     3  2026-12-08T21:00:06.9938466Z Hosted Compute Agent
     4  2026-12-08T21:00:06.9938979Z Version: 20261111.635
     5  2026-12-08T21:00:06.9939490Z Commit: b8a594ea514ff44cadb5342986c68b1eac6e22ed
     6  2026-12-08T21:00:06.9940206Z Build Date: 2026-11-11T01:49:01Z
     7  2026-12-08T21:00:06.9940769Z Worker ID: {d34bdbc8-f0a8-48aa-98d4-2d4c91751549}
     8  2026-12-08T21:00:06.9941389Z Region: eastus
     9  2026-12-08T21:00:06.9941842Z Cloud: Azure
    10  2026-12-08T21:00:06.9942281Z ##[endgroup]
    11  2026-12-08T21:00:06.9943661Z ##[group]Operating System
    12  2026-12-08T21:00:06.9944265Z Ubuntu
    13  2026-12-08T21:00:06.9945008Z 26.04.1
    14  2026-12-08T21:00:06.9945447Z LTS
    15  2026-12-08T21:00:06.9945895Z ##[endgroup]
    16  2026-12-08T21:00:06.9946419Z ##[group]Runner Image
    17  2026-12-08T21:00:06.9946939Z Image: ubuntu-26.04
    18  2026-12-08T21:00:06.9947493Z Version: 20261129.15.1
    19  2026-12-08T21:00:06.9948564Z Included Software: https://github.com/actions/runner-images/blob/ubuntu26/20261129.15/images/ubuntu/Ubuntu2604-Readme.md
    20  2026-12-08T21:00:06.9949889Z Image Release: https://github.com/actions/runner-images/releases/tag/ubuntu26%2F20261129.15
    21  2026-12-08T21:00:06.9950691Z ##[endgroup]
    22  2026-12-08T21:00:06.9951629Z ##[group]GITHUB_TOKEN Permissions
    23  2026-12-08T21:00:06.9953448Z Contents: write
    24  2026-12-08T21:00:06.9954010Z Metadata: read
    25  2026-12-08T21:00:06.9954479Z ##[endgroup]
    26  2026-12-08T21:00:06.9956860Z Secret source: Actions
    27  2026-12-08T21:00:06.9957712Z Cache mode: write
    28  2026-12-08T21:00:06.9958445Z Prepare workflow directory
    29  2026-12-08T21:00:07.0217686Z Prepare all required actions
    30  2026-12-08T21:00:07.0271947Z Getting action download info
    31  2026-12-08T21:00:07.1957404Z Download action repository 'actions/checkout@v6' (SHA:d23441a48e516b6c34aea4fa41551a30e30af803)
    32  2026-12-08T21:00:07.2778951Z Download action repository 'actions/setup-python@v6' (SHA:ece7cb06caefa5fff74198d8649806c4678c61a1)
    33  2026-12-08T21:00:07.4462088Z Complete job name: quality
    34  2026-12-08T21:00:07.5226842Z ##[group]Run actions/checkout@v6
    35  2026-12-08T21:00:07.5227526Z with:
    36  2026-12-08T21:00:07.5227901Z   persist-credentials: true
    37  2026-12-08T21:00:07.5228412Z   repository: eltonaguiar/findtorontoevents_antigravity.ca
    38  2026-12-08T21:00:07.5231410Z   token: ***REDACTED***
    39  2026-12-08T21:00:07.5231776Z   ssh-strict: true
    40  2026-12-08T21:00:07.5232138Z   ssh-user: git
```

## Jobs (1)

- 147810160473 `quality` → success

## Notes

- Collected from the local tracker + extracted logs: **0 GitHub API calls**.
- Excerpt only; secrets redacted before write. Full archives stay off-repo
  (`CANONICAL.md` rule 3: no raw logs in a public repo).
