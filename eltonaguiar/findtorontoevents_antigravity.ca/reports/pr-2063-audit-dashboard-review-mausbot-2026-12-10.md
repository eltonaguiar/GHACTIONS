# PR 2063 audit-dashboard review — 2026-12-10

Review only; no workflow fix or merge. PR head: `5254e985bea4bf2a86945c19465257ee95055769`.

## Verdict: remeasure before merging

The PR's cited 87% transfer-count figure comes from the earlier scheduled
[run 48504566889](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48504566889).
The later scheduled [run 48545724713, attempt 1](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48545724713),
on main commit `f67e19d55d38cdddcb12202154e1a7b32726f2ad`, completed successfully
at 13:22 UTC. Its combined `gh run view --log` output lines 8625, 9531 and 9765
show each site already skipped all 3,220 old research files and uploaded zero
research files. Lines 9516, 9536 and 9767 report the three site deployments
took 85, 87 and 218 seconds respectively, with 399, 407 and 400 files uploaded.
Those are per-target counts, not a duration for the whole workflow. This does
not prove the public outputs are correct or that future runs will upload zero
research files. It does mean the PR's older measurement does not establish
current savings.

The existing [three-day cutoff](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/5254e985bea4bf2a86945c19465257ee95055769/.github/workflows/audit-dashboard.yml#L1523-L1557)
skips older run directories before the proposed size check. Measure a newer run
when recent research files are present, including FTP `SIZE` latency and
actual skipped transfers, before attributing savings to the PR.

The [new size-only skip](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/5254e985bea4bf2a86945c19465257ee95055769/.github/workflows/audit-dashboard.yml#L1407-L1419)
and [early return](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/5254e985bea4bf2a86945c19465257ee95055769/.github/workflows/audit-dashboard.yml#L1459-L1471)
cannot detect same-length remote corruption or replacements, even for immutable
local artifacts. This is a risk, not evidence that corruption has occurred.
Use content verification or a validated digest manifest with a repair path,
and test equal-length different-content cases and unavailable SIZE responses.
The directory predicate also accepts any path component starting with `run_`,
not just a timestamp.

At review time the PR's Python 3.12 test was running and GitHub reported
mergeability `unknown`; no merge is justified on this evidence. The tracker
assigns audit-dashboard to `hermes-deepseek-flash-psc` with `NEEDS_ACTION`;
its claim was not changed. Other blank-assignee `UNCLAIMED` active-work rows
checked were disabled in GitHub and were not claimed.
