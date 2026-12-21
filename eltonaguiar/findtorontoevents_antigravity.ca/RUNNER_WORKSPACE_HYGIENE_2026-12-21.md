# Self-hosted runner workspaces: stale and dirty (2026-12-21)

Evidence gathered while sweeping the latest runs of every workflow:

| failure | what the log said |
|---|---|
| Clean Ledger v2 Rebuild 50865840400 | `python: can't open file .../tools/build_clean_ledger_v2.py: [Errno 2] No such file or directory` - the file is on main |
| Buy Now Analysis & Tracking 50870746234 | exit 1 after `Path '<file>' not uptodate; will not remove from working tree` |
| actionlint on PR 2536 (run 50916936883) | checked out `8db4e942d4a` (PR 2524 head) while the run's own `head_sha` was `0b33cad67d2` (PR 2536 head) |

Workspace state via ssh eaguiar2015@192.168.2.52 (all three runners busy, so nothing was cleaned):

| runner dir | HEAD | dirty files |
|---|---|---|
| gx10-runner-3 | 91d51f9c859 | 3 (genome/data/market/, genome/results/*.json) |
| runner-b | 5cd9ebeb | 1 |
| runner-c | 893b0899e | 0 |

Each runner reuses one workspace across jobs, so a job can run against a previous job's commit or leftover modified files. The processes stay busy for minutes at a time (3 Runner.Worker for 5+ min while probing), so cleaning must wait for an idle window, or the runners should be made ephemeral / given per-job cleanup.

Suggested remediation (needs an idle window or runner admin):
1. `git -C <workspace> reset --hard && git -C <workspace> clean -fd` for each `_work/.../<repo>` dir, or delete the `_work` dirs while no job runs.
2. Prefer `--ephemeral` runners, or add a job step that checks out clean (`actions/checkout` with `clean: true`, which it already defaults to - the failures show the update itself failing, not the clean).
3. Disk is at 81% on gx10; clearing build caches in the workspaces helps both problems.

## Correction / further analysis (same day)

- `tools/build_clean_ledger_v2.py` has existed on main since 2026-06-05 (#540), so "the run used a stale checkout" is NOT proven - the earlier table row overstated it. What is proven: the file was absent from the checkout at run time. Ruled out: sparse checkout (core.sparseCheckout=false; an inert .git/info/sparse-checkout file remains), skip-worktree/assume-unchanged index flags (0), and a recent addition of the file.
- The workspaces are partial clones (`remote.origin.promisor=true`, `partialclonefilter=blob:none`) on gx10-runner-3 and runner-b (runner-c is not). In a blobless clone every file is fetched lazily; a failed lazy fetch or pruned object store can leave a checkout incomplete, which matches both the missing script and the "not uptodate; will not remove" errors better than "dirty workspace" alone.
- Still the same remediation: clean/reset the workspaces in an idle window, or make the runners ephemeral. Also check the object store for corruption (`git fsck --connectivity-only`) in each workspace.

## Added by peer 43384 (2026-12-21 late), with its confidence noted

- **SOLID, measured:** kimi-feb172026-live run 50915936431 on runner-b: the tracked directory `KIMI_FEB172026` was absent at job start, `/usr/bin/bash` could not start with it as working directory, and six steps use it. Nothing ran, so nothing could log a reason - pure workspace state. This is the strongest evidence that a reused gx10 workspace can hold a checkout that is incomplete even though checkout reported success.
- **CORRELATION ONLY, mechanism unproven:** `gha_logs/` is tracked and gha-log-archive commits into it every 30 min, and some `not uptodate; will not remove` errors name files there. Four scratch-repo reproductions by 43384 could NOT produce the error, so this is not an established cause (43384 retracted its earlier claim). Do not act on it as if it were (no consumer-side .gitignore on its say-so).
- **Unresolved class:** incomplete/lazily-fetched trees on reused runners. Needs runner access or an idle window to test.
