# hc-parity

- run_id: 48186267642 (attempt 1)
- event_type: schedule
- priority_quadrant: Q3
- conclusion: success on 2026-12-08T23:23:47Z (47.0s)
- **verdict: RED**
- why: stays RED: run 48186267642 is success, which is a candidate validation run, not a fix proof
- evidence: run 48186267642 (success)

## Log evidence

```
     1  ﻿2026-12-08T23:23:50.3372821Z Current runner version: '2.338.2'
     2  2026-12-08T23:23:50.3394463Z ##[group]Runner Image Provisioner
     3  2026-12-08T23:23:50.3395191Z Hosted Compute Agent
     4  2026-12-08T23:23:50.3395671Z Version: 20261111.635
     5  2026-12-08T23:23:50.3396264Z Commit: b8a594ea514ff44cadb5342986c68b1eac6e22ed
     6  2026-12-08T23:23:50.3396858Z Build Date: 2026-11-11T01:49:01Z
     7  2026-12-08T23:23:50.3397662Z Worker ID: {f62dbb10-7d7e-4d47-969a-1d5a434ad66e}
     8  2026-12-08T23:23:50.3398300Z Region: eastus2
     9  2026-12-08T23:23:50.3398751Z Cloud: Azure
    10  2026-12-08T23:23:50.3399216Z ##[endgroup]
    11  2026-12-08T23:23:50.3400732Z ##[group]Operating System
    12  2026-12-08T23:23:50.3401232Z Ubuntu
    13  2026-12-08T23:23:50.3401740Z 26.04.1
    14  2026-12-08T23:23:50.3402164Z LTS
    15  2026-12-08T23:23:50.3402640Z ##[endgroup]
    16  2026-12-08T23:23:50.3403103Z ##[group]Runner Image
    17  2026-12-08T23:23:50.3403629Z Image: ubuntu-26.04
    18  2026-12-08T23:23:50.3404140Z Version: 20261129.15.1
    19  2026-12-08T23:23:50.3405179Z Included Software: https://github.com/actions/runner-images/blob/ubuntu26/20261129.15/images/ubuntu/Ubuntu2604-Readme.md
    20  2026-12-08T23:23:50.3406495Z Image Release: https://github.com/actions/runner-images/releases/tag/ubuntu26%2F20261129.15
    21  2026-12-08T23:23:50.3407535Z ##[endgroup]
    22  2026-12-08T23:23:50.3408508Z ##[group]GITHUB_TOKEN Permissions
    23  2026-12-08T23:23:50.3410408Z Contents: read
    24  2026-12-08T23:23:50.3410961Z Metadata: read
    25  2026-12-08T23:23:50.3411425Z ##[endgroup]
    26  2026-12-08T23:23:50.3413358Z Secret source: Actions
    27  2026-12-08T23:23:50.3414139Z Cache mode: write
    28  2026-12-08T23:23:50.3414920Z Prepare workflow directory
    29  2026-12-08T23:23:50.3673332Z Prepare all required actions
    30  2026-12-08T23:23:50.3731988Z Getting action download info
    31  2026-12-08T23:23:50.5476811Z Download action repository 'actions/checkout@v7' (SHA:3d3c42e5aac5ba805825da76410c181273ba90b1)
    32  2026-12-08T23:23:50.6454000Z Download action repository 'actions/setup-node@v7' (SHA:8fccf151e3ba8038c300f83b40c8fd1e94f9c5ce)
    33  2026-12-08T23:23:50.9037562Z Download action repository 'actions/setup-python@v7' (SHA:6d4fd22b20465ccc0f7354476588e8df7c9ca0e0)
    34  2026-12-08T23:23:51.0850539Z Download action repository 'actions/upload-artifact@v6' (SHA:b7c566a772e6b6bfb58ed0dc250532a479d7789f)
    35  2026-12-08T23:23:51.3057048Z Complete job name: hc-parity
    36  2026-12-08T23:23:51.3872467Z ##[group]Run actions/checkout@v7
    37  2026-12-08T23:23:51.3873728Z with:
    38  2026-12-08T23:23:51.3874737Z   repository: eltonaguiar/findtorontoevents_antigravity.ca
    39  2026-12-08T23:23:51.3882333Z   token: ***REDACTED***
    40  2026-12-08T23:23:51.3883190Z   ssh-strict: true
```

## Jobs (1)

- 147902005171 `hc-parity` → success

## Notes

- Collected from the local tracker + extracted logs: **0 GitHub API calls**.
- Excerpt only; secrets redacted before write. Full archives stay off-repo
  (`CANONICAL.md` rule 3: no raw logs in a public repo).
