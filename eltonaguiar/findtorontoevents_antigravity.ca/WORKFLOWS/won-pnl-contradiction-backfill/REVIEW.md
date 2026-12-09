# won-pnl-contradiction-backfill

- run_id: 47817781673 (attempt 1)
- event_type: workflow_dispatch
- priority_quadrant: Q?
- conclusion: success on 2026-12-07T12:13:10Z (107.0s)
- **verdict: PROVISIONAL_GREEN**
- why: conclusion success, no error line found in the captured excerpt
- evidence: run 47817781673 (success)

## Log evidence

```
     1  ﻿2026-12-07T12:13:15.5063634Z Current runner version: '2.338.2'
     2  2026-12-07T12:13:15.5100051Z ##[group]Runner Image Provisioner
     3  2026-12-07T12:13:15.5101542Z Hosted Compute Agent
     4  2026-12-07T12:13:15.5107446Z Version: 20261111.635
     5  2026-12-07T12:13:15.5108608Z Commit: b8a594ea514ff44cadb5342986c68b1eac6e22ed
     6  2026-12-07T12:13:15.5110006Z Build Date: 2026-11-11T01:49:01Z
     7  2026-12-07T12:13:15.5111150Z Worker ID: {95f1120a-2527-471a-ad53-4059074fb70c}
     8  2026-12-07T12:13:15.5112393Z Region: westus
     9  2026-12-07T12:13:15.5113316Z Cloud: Azure
    10  2026-12-07T12:13:15.5114243Z ##[endgroup]
    11  2026-12-07T12:13:15.5125174Z ##[group]Operating System
    12  2026-12-07T12:13:15.5126468Z Ubuntu
    13  2026-12-07T12:13:15.5127485Z 26.04.1
    14  2026-12-07T12:13:15.5128412Z LTS
    15  2026-12-07T12:13:15.5129277Z ##[endgroup]
    16  2026-12-07T12:13:15.5130300Z ##[group]Runner Image
    17  2026-12-07T12:13:15.5131285Z Image: ubuntu-26.04
    18  2026-12-07T12:13:15.5132208Z Version: 20261129.15.1
    19  2026-12-07T12:13:15.5134438Z Included Software: https://github.com/actions/runner-images/blob/ubuntu26/20261129.15/images/ubuntu/Ubuntu2604-Readme.md
    20  2026-12-07T12:13:15.5137479Z Image Release: https://github.com/actions/runner-images/releases/tag/ubuntu26%2F20261129.15
    21  2026-12-07T12:13:15.5139220Z ##[endgroup]
    22  2026-12-07T12:13:15.5141231Z ##[group]GITHUB_TOKEN Permissions
    23  2026-12-07T12:13:15.5144231Z Contents: write
    24  2026-12-07T12:13:15.5146512Z Issues: read
    25  2026-12-07T12:13:15.5147512Z Metadata: read
    26  2026-12-07T12:13:15.5148425Z ##[endgroup]
    27  2026-12-07T12:13:15.5152050Z Secret source: Actions
    28  2026-12-07T12:13:15.5153727Z Cache mode: write
    29  2026-12-07T12:13:15.5155087Z Prepare workflow directory
    30  2026-12-07T12:13:15.5556690Z Prepare all required actions
    31  2026-12-07T12:13:15.5628629Z Getting action download info
    32  2026-12-07T12:13:15.9424741Z Download action repository 'actions/checkout@v6' (SHA:d23441a48e516b6c34aea4fa41551a30e30af803)
    33  2026-12-07T12:13:16.1042984Z Download action repository 'actions/setup-python@v6' (SHA:ece7cb06caefa5fff74198d8649806c4678c61a1)
    34  2026-12-07T12:13:16.2658366Z Download action repository 'actions/upload-artifact@v6' (SHA:b7c566a772e6b6bfb58ed0dc250532a479d7789f)
    35  2026-12-07T12:13:16.5376397Z Complete job name: backfill
    36  2026-12-07T12:13:16.6301616Z ##[group]Run actions/checkout@v6
    37  2026-12-07T12:13:16.6302568Z with:
    38  2026-12-07T12:13:16.6303147Z   repository: eltonaguiar/findtorontoevents_antigravity.ca
    39  2026-12-07T12:13:16.6307919Z   token: ***REDACTED***
    40  2026-12-07T12:13:16.6308377Z   ssh-strict: true
```

## Jobs (1)

- 146624252725 `backfill` → success

## Notes

- Collected from the local tracker + extracted logs: **0 GitHub API calls**.
- Excerpt only; secrets redacted before write. Full archives stay off-repo
  (`CANONICAL.md` rule 3: no raw logs in a public repo).
